#!/usr/bin/env python3
"""Banc d'essai numérique des murs imprimés (Bâtisseuse B1).

Compare des murs extérieurs imprimés (deux peaux + cavité remplie d'isolant) à un mur du marché
(parpaing 20 cm + isolation par l'extérieur sous enduit), sur 4 critères par m² de mur :
coût (€/m²), coefficient U (W/m².K, plus c'est bas mieux c'est), CO2 (kgCO2e/m²) et marge en compression pour un R+1.

Ce n'est PAS un essai de laboratoire : les incertitudes sont traitées par Monte-Carlo (tirages uniformes dans
chaque fourchette). Chaque entrée porte sa source ; « HYP » = hypothèse à remplacer par une mesure ou un devis.
Usage : python3 banc_materiaux.py [--json resultats.json]
"""
import json, sys
import numpy as np

rng = np.random.default_rng(42)
N = 20000
U_ = lambda a, b: rng.uniform(a, b, N)

# ── Matériaux des peaux (par m³ de matériau imprimé) ─────────────────────────────────────────────
PEAUX = {
    # prix : Termix (Constructions-3D) 390 $/t ≈ 360 €/t × ~2,05 t/m³ ≈ 740 €/m³ ; COBOD : 800–1300 $/m³ pour les mortiers en sac
    "commerce": dict(nom="Mortier imprimable du commerce", prix=(700, 1200), co2=(430, 520), lam=(0.95, 1.35), fc=(30, 50),
                     src="prix Constructions-3D et COBOD ; CO2 HYP (≈ 600 kg de ciment CEM I/m³, 752 kg/t ADEME) ; λ et fc HYP"),
    # 500 kg CEM II/A-L (150 €/t vrac HYP à 380 €/t en sac, Bricodépôt) + 1,45 t de sable (20–45 €/t) + adjuvants et fibres (25–45 €)
    "site_cem2": dict(nom="Mortier gâché sur site (CEM II/A-L)", prix=(140, 330), co2=(300, 360), lam=(0.95, 1.35), fc=(30, 45),
                      src="ciment 0,38 €/kg en sac (Bricodépôt), vrac HYP ; CO2 640 kg/t (ADEME via FNTP) × 500 kg"),
    # même recette avec CEM III/A (laitier) : 467 kg/t ; prise plus lente, donc risque sur la constructibilité
    "site_cem3": dict(nom="Mortier bas carbone (CEM III/A, laitier)", prix=(140, 330), co2=(225, 275), lam=(0.95, 1.35), fc=(25, 40),
                      src="CO2 467 kg/t (ADEME via FNTP) ; prise lente : à valider par essai"),
    # béton mousse imprimable 800 kg/m³ : 7,04 MPa, λ 0,205 (Parmigiani et al. 2024)
    "mousse800": dict(nom="Béton mousse imprimable 800 kg/m³", prix=(90, 210), co2=(250, 320), lam=(0.19, 0.23), fc=(6, 8),
                      src="λ et fc : Parmigiani et al., Dev. Built Env. 2024 ; prix et CO2 HYP (≈ 450 kg de ciment/m³)"),
}
# ── Remplissages de la cavité (par m³) ───────────────────────────────────────────────────────────
REMPL = {
    "pse": dict(nom="Billes de PSE en vrac", prix=(40, 90), co2=(35, 70), lam=(0.033, 0.045),
                src="λ PSE 0,030–0,040 (guides ITE), billes un peu moins bonnes HYP ; prix et CO2 HYP"),
    "chanvre": dict(nom="Béton de chanvre (chaux-chanvre) 300–400 kg/m³", prix=(100, 500), co2=(-50, 50), lam=(0.067, 0.073),
                    src="λ : fiches Batichanvre ; prix déduit de 30–100 €/m² (tableau des isolants, DREAL Pays de la Loire) ; CO2 HYP (carbone biogénique)"),
    "mousse300": dict(nom="Béton mousse ultra-léger 300 kg/m³", prix=(40, 110), co2=(110, 160), lam=(0.065, 0.08),
                      src="λ 0,072 et 1,43 MPa : Parmigiani et al. 2024 ; prix et CO2 HYP (≈ 200 kg de ciment/m³)"),
}

# ── Coûts de mise en œuvre (HYP, à remplacer par des devis) ──────────────────────────────────────
EQUIPE = U_(100, 140)      # 3 opérateurs, €/h chargé
MACHINE = U_(25, 60)       # amortissement + entretien de la machine, €/h
VITESSE = U_(0.10, 0.20)   # vitesse moyenne de la buse, m/s
COUCHE = 0.02              # hauteur de couche, m
POSE_REMPL = U_(5, 15)     # main-d'œuvre de remplissage, €/m²
ENDUIT = U_(25, 45)        # enduit extérieur, €/m²
LIENS = U_(5, 12)          # attaches composites entre peaux (variante sans voiles), €/m²
RSE, RSI = 0.04, 0.13      # résistances superficielles (ISO 6946)

# Mur du marché : parpaing 20 cm posé 50–85 €/m² (ABC Travaux 2026) + ITE PSE sous enduit 100–180 €/m² (guides 2026)
REF_COUT = U_(50, 85) + U_(100, 180)
REF_U = 1 / (RSE + RSI + 0.23 + 0.14 / U_(0.030, 0.040) + 0.02)   # parpaing R ≈ 0,23 ; PSE 14 cm
REF_CO2 = U_(30, 55)       # HYP : blocs béton + PSE + enduit

def tirer(d):
    return {k: U_(*v) for k, v in d.items() if isinstance(v, tuple)}

def mur(peau, rempl, cav, voile="dense", s=0.05, pas=0.6, ep_voile=0.05, coupure=0.0, attaches=False):
    """Mur à 2 peaux d'épaisseur s, cavité cav, voiles perpendiculaires tous les `pas` m (ou liens).
    coupure > 0 : voiles « rompus », arrêtés à `coupure` m de la peau extérieure (isolant continu + attaches)."""
    P, F = tirer(PEAUX[peau]), tirer(REMPL[rempl])
    if voile == "liens":
        phi, lam_v, prix_v, co2_v = 0.0, 0.0, 0.0, 0.0
    else:
        V = tirer(PEAUX["mousse800" if voile == "mousse" else peau])
        phi, lam_v, prix_v, co2_v = ep_voile / pas, V["lam"], V["prix"], V["co2"]
    # coefficient U, méthode combinée ISO 6946 (moyenne des bornes haute et basse)
    r_peaux = 2 * s / P["lam"]
    if phi > 0:
        ca, g = cav - coupure, coupure                     # partie traversée par les voiles, isolant continu
        r1 = RSE + r_peaux + ca / lam_v + g / F["lam"] + RSI
        r2 = RSE + r_peaux + cav / F["lam"] + RSI
        r_haut = 1 / (phi / r1 + (1 - phi) / r2)
        r_bas = RSE + r_peaux + ca / (phi * lam_v + (1 - phi) * F["lam"]) + g / F["lam"] + RSI
        u = 2 / (r_haut + r_bas) * (1.04 if attaches else 1)
    else:
        u = 1 / (RSE + r_peaux + cav / F["lam"] + RSI) * 1.04   # +4 % pour les attaches (HYP)
    v_peaux, v_voiles, v_rempl = 2 * s, phi * (cav - coupure), cav - phi * (cav - coupure)
    # temps d'impression par m² de mur : 2 peaux + voiles, sur toutes les couches
    chemin = (2 + (cav / pas if voile != "liens" else 0)) / COUCHE          # m de cordon par m² de mur
    heures = chemin / VITESSE / 3600
    cout = (v_peaux * P["prix"] + v_voiles * prix_v + v_rempl * F["prix"]
            + heures * (EQUIPE + MACHINE) + POSE_REMPL + ENDUIT + (LIENS if voile == "liens" or coupure > 0 or attaches else 0))
    co2 = v_peaux * P["co2"] + v_voiles * co2_v + v_rempl * F["co2"]
    # contrainte de compression en R+1 : 45 kN/m à l'ELU (HYP : toiture + plancher bois + poids propre)
    sigma = 0.045 / (2 * s + phi * (cav - coupure))                       # MPa
    marge = P["fc"] / 1.5 / sigma                                         # fc / γ 1,5, rapport à la contrainte
    return dict(cout=cout, u=u, co2=co2, ep=2 * s + cav, marge=marge, heures=heures)

CONFIGS = [
    ("P1", "Imprimé « marché » : mortier du commerce + PSE", dict(peau="commerce", rempl="pse", cav=0.20)),
    ("P2", "Imprimé économique : mortier gâché sur site + PSE", dict(peau="site_cem2", rempl="pse", cav=0.20)),
    ("P3", "Imprimé bas carbone : laitier + béton de chanvre", dict(peau="site_cem3", rempl="chanvre", cav=0.30)),
    ("P4", "RISQUE brevet EP4179171 si mousse ajoutée en ligne : voiles en mousse + mousse 300", dict(peau="site_cem2", rempl="mousse300", cav=0.28, voile="mousse")),
    ("P5", "Imprimé sans voiles (attaches) + PSE", dict(peau="site_cem2", rempl="pse", cav=0.18, voile="liens")),
    ("P6", "Monomur imprimé en béton mousse 800, 50 cm", None),
    ("P7", "Imprimé : voiles espacés de 1,5 m + PSE", dict(peau="site_cem2", rempl="pse", cav=0.20, pas=1.5)),
    ("P8", "BLOQUÉ (brevet Saint-Gobain EP4041509) : voiles rompus + PSE", dict(peau="site_cem2", rempl="pse", cav=0.20, coupure=0.08)),
    ("P9", "BLOQUÉ (brevet Saint-Gobain EP4041509) : laitier, voiles rompus + chanvre", dict(peau="site_cem3", rempl="chanvre", cav=0.30, coupure=0.10)),
    ("R1", "RETENU éco : voiles traversants tous les 1,5 m + attaches, cavité 28 cm + PSE", dict(peau="site_cem2", rempl="pse", cav=0.28, pas=1.5, attaches=True)),
    ("R2", "RETENU bas carbone : laitier, voiles tous les 1,5 m + attaches, cavité 44 cm + chanvre", dict(peau="site_cem3", rempl="chanvre", cav=0.44, pas=1.5, attaches=True)),
    ("R3", "À TESTER : sans voiles, attaches seules, cavité 20 cm + PSE", dict(peau="site_cem2", rempl="pse", cav=0.20, voile="liens")),
]

def monomur():
    P = tirer(PEAUX["mousse800"]); e = 0.50
    u = 1 / (RSE + e / P["lam"] + RSI)
    heures = (4 / COUCHE) / VITESSE / 3600          # ≈ 4 cordons de front pour 50 cm (HYP)
    cout = e * P["prix"] + heures * (EQUIPE + MACHINE) + ENDUIT
    return dict(cout=cout, u=u, co2=e * P["co2"], ep=e, marge=P["fc"] / 1.5 / (0.045 / e), heures=heures)

q = lambda x: [float(np.percentile(x, p)) for p in (10, 50, 90)]
res = [dict(id="REF", nom="Marché : parpaing 20 cm + isolation extérieure PSE", cout=q(REF_COUT), u=q(REF_U), co2=q(REF_CO2),
            ep=0.36, marge=None, p_moins_cher=None)]
for cid, nom, kw in CONFIGS:
    r = monomur() if kw is None else mur(**kw)
    res.append(dict(id=cid, nom=nom, cout=q(r["cout"]), u=q(r["u"]), co2=q(r["co2"]), ep=round(float(np.median(r["ep"])), 2),
                    marge=round(float(np.median(r["marge"])), 1), heures_m2=round(float(np.median(r["heures"])), 3),
                    p_moins_cher=round(float(np.mean(r["cout"] < REF_COUT)), 2), u_ok=round(float(np.mean(r["u"] <= 0.25)), 2)))

if __name__ == "__main__":
    f = lambda t: f"{t[1]:.0f} ({t[0]:.0f}–{t[2]:.0f})"
    print(f"{'':4} {'coût €/m²':>17} {'U W/m².K':>17} {'CO2 kg/m²':>15} {'ép. m':>6} {'marge R+1':>9} {'P(moins cher)':>13} {'P(U≤0,25)':>9}")
    for r in res:
        print(f"{r['id']:4} {f(r['cout']):>17} {r['u'][1]:.3f} ({r['u'][0]:.2f}–{r['u'][2]:.2f}) {f(r['co2']):>15} {r['ep']:>6} "
              f"{'' if r['marge'] is None else r['marge']:>9} {'' if r['p_moins_cher'] is None else r['p_moins_cher']:>13} {r.get('u_ok', ''):>9}  {r['nom']}")
    if "--json" in sys.argv:
        json.dump(res, open(sys.argv[sys.argv.index("--json") + 1], "w"), ensure_ascii=False, indent=1)
