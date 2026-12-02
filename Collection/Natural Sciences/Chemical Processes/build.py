"""Regenerate Process.tsv for the Chemical Processes deck.

This is the manifest "build" step for anki_sync.py. Needs RDKit and numpy.
Run by hand from this directory if you want:  python build.py

Each process is written below as reaction SMILES with atom-map numbers: an atom
with the same map number on both sides is the same atom, so the card can move
it from its place in the reactants to its place in the products. Bonds present
on only one side fade out (broken) or in (formed). Atoms with no map number
appear or vanish (e.g. an O the arrow label says comes from elsewhere).

A side is a list of species. A species is one SMILES (it may hold several
fragments, e.g. "[Na+].[OH-]" or two O2 molecules for "2 O2") drawn as one block
with one name under it; "+" signs go between species. Hydrogens are implicit
unless written as mapped [H:n] atoms, which are then drawn and tracked; use
that where the H atoms are the point (proton transfer, hydrogenation).

The layout (RDKit 2D coordinates, aligned so atoms move as little as possible)
goes into the note's Data field as JSON; the card template's script draws and
animates it. Multi-step processes have one entry per step in "steps".
"""
import csv
import json
import os

import numpy as np
from rdkit import Chem
from rdkit.Chem import rdDepictor
from rdkit.Geometry import Point2D

HERE = os.path.dirname(os.path.abspath(__file__))
GAP = 1.6  # space between species, in RDKit bond-length units (~1.5)

PROCESSES = [
    {
        "name": "Combustion",
        "kind": "Redox",
        "equation": "CH₄ + 2 O₂ → CO₂ + 2 H₂O",
        "notes": "Burning a fuel in oxygen. Every C–H and O=O bond breaks; the carbon ends up in CO₂ and the hydrogens in water. The new C=O and O–H bonds are much stronger than the ones broken, so the reaction releases a lot of heat. The same overall reaction powers gas stoves, car engines and your cells.",
        "steps": [{
            "r": ["[C:1]([H:6])([H:7])([H:8])[H:9]", "[O:2]=[O:3].[O:4]=[O:5]"],
            "p": ["[O:2]=[C:1]=[O:4]", "[H:6][O:3][H:7].[H:8][O:5][H:9]"],
            "rn": ["Methane", "2 Oxygen"], "pn": ["Carbon dioxide", "2 Water"],
            "above": "spark / flame", "below": "",
        }],
    },
    {
        "name": "Neutralization",
        "kind": "Acid–base",
        "equation": "HCl + NaOH → NaCl + H₂O",
        "notes": "An acid gives its proton (H⁺) to a base. Here hydroxide takes the H from HCl to make water, leaving Na⁺ and Cl⁻ as dissolved salt. Every acid–base reaction is a proton moving from one place to another.",
        "steps": [{
            "r": ["[Cl:1][H:4]", "[Na+:2].[O-:3][H:5]"],
            "p": ["[Na+:2].[Cl-:1]", "[H:4][O:3][H:5]"],
            "rn": ["Hydrochloric acid", "Sodium hydroxide"], "pn": ["Sodium chloride", "Water"],
            "above": "in water", "below": "",
        }],
    },
    {
        "name": "Fischer esterification",
        "kind": "Condensation",
        "equation": "CH₃COOH + C₂H₅OH ⇌ CH₃COOC₂H₅ + H₂O",
        "notes": "A carboxylic acid and an alcohol join into an ester, giving off water. The acid loses its OH and the alcohol loses its H, so the new C–O bond goes to the alcohol's oxygen. Esters give fruits much of their smell.",
        "steps": [{
            "r": ["[CH3:1][C:2](=[O:3])[OH:4]", "[OH:5][CH2:6][CH3:7]"],
            "p": ["[CH3:1][C:2](=[O:3])[O:5][CH2:6][CH3:7]", "[OH2:4]"],
            "rn": ["Acetic acid", "Ethanol"], "pn": ["Ethyl acetate", "Water"],
            "above": "H⁺ catalyst, heat", "below": "",
        }],
    },
    {
        "name": "Saponification",
        "kind": "Hydrolysis",
        "equation": "CH₃COOC₂H₅ + NaOH → CH₃COONa + C₂H₅OH",
        "notes": "A strong base splits an ester into a carboxylate salt and an alcohol. Done to fats (esters of glycerol and long fatty acids) with lye, this is how soap is made: the long-chain sodium carboxylates are soap.",
        "steps": [{
            "r": ["[CH3:1][C:2](=[O:3])[O:4][CH2:5][CH3:6]", "[Na+:7].[OH-:8]"],
            "p": ["[CH3:1][C:2](=[O:3])[O-:8].[Na+:7]", "[OH:4][CH2:5][CH3:6]"],
            "rn": ["Ethyl acetate", "Sodium hydroxide"], "pn": ["Sodium acetate", "Ethanol"],
            "above": "heat", "below": "",
        }],
    },
    {
        "name": "Hydrogenation",
        "kind": "Addition",
        "equation": "C₂H₄ + H₂ → C₂H₆",
        "notes": "H₂ adds across a C=C double bond on a metal catalyst, leaving only single bonds. The same reaction turns liquid vegetable oils into solid margarine and shortening (partial hydrogenation also made trans fats).",
        "steps": [{
            "r": ["[CH2:1]=[CH2:2]", "[H:3][H:4]"],
            "p": ["[H:3][CH2:1][CH2:2][H:4]"],
            "rn": ["Ethylene", "Hydrogen"], "pn": ["Ethane"],
            "above": "Ni or Pt catalyst", "below": "",
        }],
    },
    {
        "name": "Addition polymerization",
        "kind": "Polymerization",
        "equation": "n CH₂=CH₂ → –(CH₂–CH₂)ₙ–",
        "notes": "Each monomer's C=C opens up and links to the next, so thousands of small molecules join into one long chain with no by-product. Ethylene gives polyethylene, the most common plastic; styrene, propylene and vinyl chloride polymerize the same way.",
        "steps": [{
            "r": ["[CH2:1]=[CH2:2].[CH2:3]=[CH2:4].[CH2:5]=[CH2:6]"],
            "p": ["*[CH2:1][CH2:2][CH2:3][CH2:4][CH2:5][CH2:6]*"],
            "rn": ["Ethylene (×n)"], "pn": ["Polyethylene"],
            "above": "catalyst or radical initiator", "below": "", "pre": "product",
        }],
    },
    {
        "name": "Peptide bond formation",
        "kind": "Condensation",
        "equation": "Gly + Ala → Gly-Ala + H₂O",
        "notes": "The carboxyl group of one amino acid joins the amino group of the next, giving off water. The new C–N bond is a peptide (amide) bond. Ribosomes repeat this hundreds of times to build every protein.",
        "steps": [{
            "r": ["[NH2:1][CH2:2][C:3](=[O:4])[OH:5]", "[NH2:6][CH:7]([CH3:8])[C:9](=[O:10])[OH:11]"],
            "p": ["[NH2:1][CH2:2][C:3](=[O:4])[NH:6][CH:7]([CH3:8])[C:9](=[O:10])[OH:11]", "[OH2:5]"],
            "rn": ["Glycine", "Alanine"], "pn": ["Glycylalanine (a dipeptide)", "Water"],
            "above": "ribosome", "below": "",
        }],
    },
    {
        "name": "Alcoholic fermentation",
        "kind": "Fermentation",
        "equation": "C₆H₁₂O₆ → 2 C₂H₅OH + 2 CO₂",
        "notes": "Yeast without oxygen breaks each glucose into two ethanol and two CO₂, keeping a little energy. The CO₂ raises bread and carbonates beer; the ethanol makes alcoholic drinks. This shows the overall change; the real pathway (glycolysis, then two more steps) has about a dozen enzymes.",
        "steps": [{
            "r": ["[O:11]=[CH:1][CH:2]([OH:12])[CH:3]([OH:13])[CH:4]([OH:14])[CH:5]([OH:15])[CH2:6][OH:16]"],
            "p": ["[OH:11][CH2:1][CH3:2].[CH3:5][CH2:6][OH:16]", "[O:12]=[C:3]=[O:13].[O:14]=[C:4]=[O:15]"],
            "rn": ["Glucose (open-chain form)"], "pn": ["2 Ethanol", "2 Carbon dioxide"],
            "above": "yeast, no O₂", "below": "",
        }],
    },
    {
        "name": "Haber process",
        "kind": "Industrial synthesis",
        "equation": "N₂ + 3 H₂ ⇌ 2 NH₃",
        "notes": "Nitrogen from the air is fixed into ammonia over an iron catalyst at high temperature and pressure. Breaking the N≡N triple bond is the hard part. Ammonia fertilizer made this way feeds roughly half the world's population.",
        "steps": [{
            "r": ["[N:1]#[N:2]", "[H:3][H:4].[H:5][H:6].[H:7][H:8]"],
            "p": ["[N:1]([H:3])([H:5])[H:7].[N:2]([H:4])([H:6])[H:8]"],
            "rn": ["Nitrogen", "3 Hydrogen"], "pn": ["2 Ammonia"],
            "above": "Fe catalyst", "below": "~450 °C, ~200 atm",
        }],
    },
    {
        "name": "Carbon dioxide dissolving in water",
        "kind": "Hydration",
        "equation": "CO₂ + H₂O ⇌ H₂CO₃",
        "notes": "Water's oxygen bonds to the carbon of CO₂, making carbonic acid, a weak acid. This is why fizzy drinks taste sharp, why rising CO₂ makes the oceans more acidic, and how blood carries CO₂ (the enzyme carbonic anhydrase speeds it up a millionfold).",
        "steps": [{
            "r": ["[O:1]=[C:2]=[O:3]", "[OH2:4]"],
            "p": ["[O:1]=[C:2]([OH:3])[OH:4]"],
            "rn": ["Carbon dioxide", "Water"], "pn": ["Carbonic acid"],
            "above": "", "below": "",
        }],
    },
    {
        "name": "Alcohol oxidation",
        "kind": "Oxidation · 2 steps",
        "equation": "C₂H₅OH → CH₃CHO → CH₃COOH",
        "notes": "Removing two hydrogens turns ethanol into acetaldehyde; adding an oxygen turns that into acetic acid. Your liver does this with two enzymes (acetaldehyde is what makes hangovers unpleasant), and bacteria do it to turn wine into vinegar.",
        "steps": [
            {
                "r": ["[CH3:1][CH2:2][OH:3]"],
                "p": ["[CH3:1][CH:2]=[O:3]"],
                "rn": ["Ethanol"], "pn": ["Acetaldehyde"],
                "above": "− 2 H", "below": "alcohol dehydrogenase",
            },
            {
                "r": ["[CH3:1][CH:2]=[O:3]"],
                "p": ["[CH3:1][C:2](=[O:3])[OH:4]"],
                "rn": ["Acetaldehyde"], "pn": ["Acetic acid"],
                "above": "+ O", "below": "aldehyde dehydrogenase",
            },
        ],
    },
]

SUB = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")
SUP = {1: "⁺", -1: "⁻", 2: "²⁺", -2: "²⁻", 3: "³⁺", -3: "³⁻"}
H_FIRST = {"O", "S", "F", "Cl", "Br", "I"}  # write H2O, HCl, H2S rather than OH2, ClH


def parse(smiles):
    ps = Chem.SmilesParserParams()
    ps.removeHs = False
    m = Chem.MolFromSmiles(smiles, ps)
    if m is None:
        raise SystemExit(f"bad SMILES {smiles}")
    Chem.Kekulize(m, clearAromaticFlags=False)
    return m


def key(atom, side, si):
    n = atom.GetAtomMapNum()
    return f"m{n}" if n else f"{side}{si}_{atom.GetIdx()}"


def kabsch(src, dst):
    """Rotation (or reflection) + translation that best maps src points onto dst."""
    src, dst = np.asarray(src, float), np.asarray(dst, float)
    cs, cd = src.mean(0), dst.mean(0)
    if len(src) < 2:
        return lambda P: np.asarray(P) - cs + cd
    U, _, Vt = np.linalg.svd((src - cs).T @ (dst - cd))
    R = (U @ Vt).T
    return lambda P: (np.asarray(P) - cs) @ R.T + cd


def coords(m, fixed=None):
    cmap = {i: Point2D(float(x), float(y)) for i, (x, y) in (fixed or {}).items()}
    rdDepictor.Compute2DCoords(m, canonOrient=not cmap, coordMap=cmap)
    c = m.GetConformer()
    P = np.array([[c.GetAtomPosition(i).x, c.GetAtomPosition(i).y] for i in range(m.GetNumAtoms())])
    frags = Chem.GetMolFrags(m)
    if len(frags) > 1 and not cmap:
        # RDKit packs separate fragments (ions of a salt, copies of a molecule) tightly; space them in a row
        x = 0.0
        for fr in frags:
            fr = list(fr)
            lo, hi = P[fr].min(0), P[fr].max(0)
            ion = len(fr) == 1 or all(m.GetAtomWithIdx(i).GetFormalCharge() != 0 for i in fr[:1])
            P[fr] -= [lo[0] - x, (lo[1] + hi[1]) / 2]
            x += hi[0] - lo[0] + (1.1 if ion else 1.4)
        P -= [x / 2, 0]
    return P


def pack(blocks):
    """Lay species left to right, vertically centred, the whole row centred on 0."""
    out, x = [], 0.0
    for P in blocks:
        lo, hi = P.min(0), P.max(0)
        out.append(P - [lo[0] - x, (lo[1] + hi[1]) / 2])
        x += hi[0] - lo[0] + GAP * 2
    total = x - GAP * 2
    return [P - [total / 2, 0] for P in out]


def label(atom, pos, nbr_pos):
    el, h, q = atom.GetSymbol(), atom.GetTotalNumHs(), atom.GetFormalCharge()
    if el == "*":
        return "…"
    if el == "C" and atom.GetDegree() > 0 and q == 0:
        nb = [n.GetSymbol() for n in atom.GetNeighbors()]
        if all(x == "H" for x in nb) or ("C" not in nb and len(nb) <= 2):
            return "C"  # methane with explicit H atoms; CO2 (else O=C=O reads as O=O)
        return ""
    hs = "" if h == 0 else ("H" if h == 1 else f"H{h}".translate(SUB))
    chg = SUP.get(q, "")
    if atom.GetDegree() == 0:
        if not hs:
            return el + chg
        if el == "O" and q == -1:
            return "OH⁻"
        return (hs + el if el in H_FIRST else el + hs) + chg
    if not hs:
        return el + chg
    dx = sum(p[0] - pos[0] for p in nbr_pos)  # put the H on the side away from the bonds
    return (hs + el + chg) if dx > 0.3 else (el + hs + chg)


def state(mols, positions, side, korder, names, side_names=False):
    atoms, bonds, plus, labels = {}, [], [], []
    for si, (m, P) in enumerate(zip(mols, positions)):
        for a in m.GetAtoms():
            i = a.GetIdx()
            nbr = [P[n.GetIdx()] for n in a.GetNeighbors()]
            atoms[key(a, side, si)] = [round(P[i][0], 3), round(-P[i][1], 3), a.GetSymbol(), label(a, P[i], nbr)]
        ri = m.GetRingInfo()
        for b in m.GetBonds():
            pair = tuple(sorted((key(b.GetBeginAtom(), side, si), key(b.GetEndAtom(), side, si))))
            order = {Chem.BondType.DOUBLE: 2, Chem.BondType.TRIPLE: 3}.get(b.GetBondType(), 1)
            if b.GetIsAromatic():
                order = korder.setdefault(pair, order)  # one Kekulé pattern per ring across states
            ring = None
            rings = [r for r in ri.BondRings() if b.GetIdx() in r]
            if rings:
                r = min(rings, key=len)
                ring = sorted({key(m.GetBondWithIdx(x).GetBeginAtom(), side, si) for x in r} |
                              {key(m.GetBondWithIdx(x).GetEndAtom(), side, si) for x in r})
            bonds.append([pair[0], pair[1], order, ring])
        lo, hi = P.min(0), P.max(0)
        if side_names:
            labels.append([round(hi[0] + 0.7, 3), round(-(lo[1] + hi[1]) / 2, 3), names[si], "start"])
        else:
            labels.append([round((lo[0] + hi[0]) / 2, 3), round(-lo[1] + 1.1, 3), names[si]])
    byx = sorted(positions, key=lambda P: P.min(0)[0])
    for P1, P2 in zip(byx, byx[1:]):
        if P2.min(0)[0] > P1.max(0)[0]:
            plus.append([round((P1.max(0)[0] + P2.min(0)[0]) / 2, 3), 0])
    return {"atoms": atoms, "bonds": bonds, "plus": plus, "names": labels}


def build_step(st, korder, carry):
    R, Pm = [parse(s) for s in st["r"]], [parse(s) for s in st["p"]]
    assert len(R) == len(st["rn"]) and len(Pm) == len(st["pn"]), st["rn"]
    rmaps = [a.GetAtomMapNum() for m in R for a in m.GetAtoms() if a.GetAtomMapNum()]
    pmaps = [a.GetAtomMapNum() for m in Pm for a in m.GetAtoms() if a.GetAtomMapNum()]
    assert len(set(rmaps)) == len(rmaps) and len(set(pmaps)) == len(pmaps), f"repeated map number in {st['rn']}"
    for m in R + Pm:
        for a in m.GetAtoms():
            if a.GetAtomMapNum():
                other = [b for mm in (Pm if m in R else R) for b in mm.GetAtoms() if b.GetAtomMapNum() == a.GetAtomMapNum()]
                assert not other or other[0].GetSymbol() == a.GetSymbol(), f"map {a.GetAtomMapNum()} changes element"
    if st.get("pre") == "product":
        # Lay the reactants out where their atoms will end up, then pull the pieces apart.
        prodP = [coords(m) for m in Pm]
        mp = {m.GetAtomWithIdx(i).GetAtomMapNum(): prodP[si][i] for si, m in enumerate(Pm) for i in range(m.GetNumAtoms())}
        rpos = []
        for m in R:
            P = np.array([mp[a.GetAtomMapNum()] for a in m.GetAtoms()], float)
            frags = Chem.GetMolFrags(m)
            c = P.mean(0)
            for fr in frags:
                fr = list(fr)
                d = P[fr].mean(0) - c
                n = np.linalg.norm(d)
                if n > 1e-6:
                    P[fr] += d / n * 0.9
            rpos.append(P)
        rpos = pack(rpos)
    else:
        rpos = []
        for m in R:
            fixed = {a.GetIdx(): carry[a.GetAtomMapNum()] for a in m.GetAtoms() if a.GetAtomMapNum() in carry}
            rpos.append(coords(m, fixed if len(fixed) >= 3 else None))
        rpos = pack(rpos)
    rmap = {a.GetAtomMapNum(): (si, rpos[si][a.GetIdx()])
            for si, m in enumerate(R) for a in m.GetAtoms() if a.GetAtomMapNum()}
    ppos = []
    for m in Pm:
        mapped = [a for a in m.GetAtoms() if a.GetAtomMapNum() in rmap]
        src = {}
        for a in mapped:
            src.setdefault(rmap[a.GetAtomMapNum()][0], []).append(a)
        fixed = None
        if len(Chem.GetMolFrags(m)) == 1 and src:
            main = max(src.values(), key=len)
            if len(main) >= 3 and len(main) == len(mapped):
                fixed = {a.GetIdx(): rmap[a.GetAtomMapNum()][1] for a in main}
        P = coords(m, fixed)
        if mapped and fixed is None and len(Chem.GetMolFrags(m)) == 1:
            P = kabsch([P[a.GetIdx()] for a in mapped], [rmap[a.GetAtomMapNum()][1] for a in mapped])(P)
        ppos.append(P)
    order = sorted(range(len(Pm)), key=lambda i: ppos[i].mean(0)[0])
    for j, P in zip(order, pack([ppos[i] for i in order])):
        ppos[j] = P
    A = state(R, rpos, "r", korder, st["rn"])
    B = state(Pm, ppos, "p", korder, st["pn"])
    newcarry = {m.GetAtomWithIdx(i).GetAtomMapNum(): ppos[si][i]
                for si, m in enumerate(Pm) for i in range(m.GetNumAtoms()) if m.GetAtomWithIdx(i).GetAtomMapNum()}
    return {"A": A, "B": B, "above": st["above"], "below": st["below"]}, newcarry


def main():
    rows = []
    names = [p["name"] for p in PROCESSES]
    assert len(set(names)) == len(names), "duplicate process name"
    for p in PROCESSES:
        korder, carry, steps = {}, {}, []
        for st in p["steps"]:
            s, carry = build_step(st, korder, carry)
            steps.append(s)
        data = json.dumps({"steps": steps}, ensure_ascii=False, separators=(",", ":"))
        rows.append([p["name"], p["kind"], p["equation"], p["notes"], data, "chemical_processes"])
    with open(os.path.join(HERE, "Process.tsv"), "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(["Name", "Kind", "Equation", "Notes", "Data", "Tags"])
        w.writerows(rows)
    print(f"wrote Process.tsv: {len(rows)} processes, {sum(len(p['steps']) for p in PROCESSES)} steps")


if __name__ == "__main__":
    main()
