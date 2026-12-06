#!/usr/bin/env python3
"""Ajoute l'encadré « Montants à vérifier » en tête des books formateur
et une note sur les diapositives de synthèse qui donnent des montants.
Usage : python3 ajouter_alerte_books.py <fichier.docx|.pptx> ... --sortie <dossier>
Le script ne pose pas l'encadré deux fois."""
import sys, pathlib, copy, argparse
from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.text.paragraph import Paragraph

TITRE = "Montants à vérifier avant chaque séance"
TEXTE = ("Les montants de ce book dépendent des paramètres réglementaires en vigueur lors de sa rédaction "
         "(plafonds, taux, franchises) et peuvent avoir changé depuis. Avant chaque séance, ouvrez la page "
         "« Corrigés à jour » de l'espace formateur : elle signale les montants qui ont changé. "
         "En cas d'écart, annoncez la valeur à jour.")
NOTE_PPTX = ("Montants calculés avec les paramètres en vigueur à la rédaction de ce support : vérifiez-les avant la "
             "séance dans la page « Corrigés à jour » de l'espace formateur, et annoncez la valeur à jour en cas d'écart.")
PRUNE, PRUNE_L = "8C1E70", "F4E6EE"
SAUTS_A_RETIRER = {"TMK_Conso1_Book_formateur.docx"}

def el(tag, **attrs):
    e = OxmlElement(tag)
    for k, v in attrs.items(): e.set(qn(k), v)
    return e

POLICE = [None]
def run(texte, gras=False, couleur=None, taille=None):
    r = el("w:r"); rp = el("w:rPr")
    if POLICE[0] is not None: rp.append(copy.deepcopy(POLICE[0]))
    if gras: rp.append(el("w:b"))
    if couleur: rp.append(el("w:color", **{"w:val": couleur}))
    if taille: rp.append(el("w:sz", **{"w:val": str(taille)}))
    r.append(rp); t = el("w:t"); t.text = texte; t.set(qn("xml:space"), "preserve"); r.append(t)
    return r

def para(runs, apres=0, garder=False):
    p = el("w:p"); pp = el("w:pPr")
    if garder: pp.append(el("w:keepNext"))
    pp.append(el("w:spacing", **{"w:before": "0", "w:after": str(apres)}))
    p.append(pp)
    for r in runs: p.append(r)
    return p

def encadre(taille):
    tbl = el("w:tbl"); tp = el("w:tblPr")
    tp.append(el("w:tblW", **{"w:w": "5000", "w:type": "pct"}))
    b = el("w:tblBorders")
    for c in ("top", "bottom", "right", "insideH", "insideV"):
        b.append(el("w:" + c, **{"w:val": "nil"}))
    b.append(el("w:left", **{"w:val": "single", "w:sz": "24", "w:space": "0", "w:color": PRUNE}))
    tp.append(b)
    m = el("w:tblCellMar")
    for c, v in (("top", "100"), ("bottom", "100"), ("left", "180"), ("right", "140")):
        m.append(el("w:" + c, **{"w:w": v, "w:type": "dxa"}))
    tp.append(m); tbl.append(tp)
    g = el("w:tblGrid"); g.append(el("w:gridCol", **{"w:w": "9638"})); tbl.append(g)
    tr = el("w:tr"); trp = el("w:trPr"); trp.append(el("w:cantSplit")); tr.append(trp)
    tc = el("w:tc"); tcp = el("w:tcPr")
    tcp.append(el("w:tcW", **{"w:w": "5000", "w:type": "pct"}))
    tcp.append(el("w:shd", **{"w:val": "clear", "w:color": "auto", "w:fill": PRUNE_L}))
    tc.append(tcp)
    tc.append(para([run(TITRE, gras=True, couleur="5E1349", taille=taille)], apres=60, garder=True))
    tc.append(para([run(TEXTE, taille=taille)]))
    tr.append(tc); tbl.append(tr)
    return tbl

def taille_corps(doc):
    for p in doc.paragraphs:
        for r in p.runs:
            if r.text.strip() and r.font.size: return int(r.font.size.pt * 2)
    st = doc.styles["Normal"].font.size
    return int(st.pt * 2) if st else 20

def docx(chemin, sortie, remplacements=()):
    doc = Document(chemin)
    body = doc.element.body
    if TITRE in "".join(t.text or "" for t in body.iter(qn("w:t"))):
        print("déjà posé :", chemin.name); doc.save(sortie / chemin.name); return
    enfants = list(body.iterchildren())
    i0 = next(i for i, e in enumerate(enfants) if e.tag == qn("w:tbl"))   # bandeau de titre
    ancre = enfants[i0]
    for e in enfants[i0 + 1:]:
        txt = "".join(t.text or "" for t in e.iter(qn("w:t"))).strip()
        if e.tag != qn("w:p"): break
        if not txt: continue
        sty = e.find(".//" + qn("w:pStyle"))
        if sty is None or not sty.get(qn("w:val")).startswith("Heading"):
            ancre = e                                                      # chapeau d'introduction
        break
    POLICE[0] = None
    for rf in ancre.iter(qn("w:rFonts")):
        POLICE[0] = rf; break
    if POLICE[0] is None:
        for rf in body.iter(qn("w:rFonts")):
            POLICE[0] = rf; break
    box = encadre(taille_corps(doc))
    ancre.addnext(box)
    box.addprevious(para([], apres=0))                                    # respiration avant l'encadré
    # Conso 1 : l'encadré fait déborder le déroulé de deux lignes sur une page sinon vide ;
    # on retire le premier saut de page manuel pour que la suite remonte, sans réduire le texte.
    if chemin.name in SAUTS_A_RETIRER:
        for p in list(body.iter(qn("w:p"))):
            if any(b.get(qn("w:type")) == "page" for b in p.iter(qn("w:br"))) and \
               not "".join(t.text or "" for t in p.iter(qn("w:t"))).strip():
                p.getparent().remove(p); break
    n = 0
    for ancien, nouveau in remplacements:
        for p in doc.element.body.iter(qn("w:p")):
            P = Paragraph(p, doc)
            if ancien in P.text:
                import importlib.util
                spec = importlib.util.spec_from_file_location("g", pathlib.Path(__file__).with_name("generer_documents_stagiaires.py"))
                g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
                n += g.remplacer_dans_paragraphe(P, ancien, nouveau)
    doc.save(sortie / chemin.name)
    print("encadré posé :", chemin.name, "· remplacements :", n)

def pptx(chemin, sortie, diapos):
    from pptx import Presentation
    pr = Presentation(chemin)
    for i in diapos:
        s = pr.slides[i - 1]
        tf = s.notes_slide.notes_text_frame
        if NOTE_PPTX in tf.text: continue
        if tf.text.strip():
            p = tf.add_paragraph(); p.text = ""
            p = tf.add_paragraph()
        else:
            p = tf.paragraphs[0]
        p.text = NOTE_PPTX
    pr.save(sortie / chemin.name)
    print("note ajoutée :", chemin.name, diapos)

CONSO4 = [
    ("; à revérifier avant le 25 janvier.", " ; avant chaque séance, la page « Corrigés à jour » signale ceux qui ont changé depuis."),
    ("(42,97 € au 19/10/2026)", "(42,97 € à la rédaction de ce book)"),
    ("Si une valeur change, mettre à jour les corrigés des cas 1 et 3, le test de réactivation et ce book.",
     "La page « Corrigés à jour » de l'espace formateur fait ce contrôle : elle recalcule les montants de ce book "
     "avec les paramètres actuels et signale ceux qui ont changé. Les corrigés en ligne et le test de réactivation "
     "se mettent à jour seuls."),
]

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("fichiers", nargs="+"); ap.add_argument("--sortie", required=True)
    a = ap.parse_args(); out = pathlib.Path(a.sortie); out.mkdir(parents=True, exist_ok=True)
    for f in map(pathlib.Path, a.fichiers):
        if f.suffix == ".docx":
            docx(f, out, CONSO4 if f.name.startswith("TMK_Conso4_Book") else ())
        elif f.suffix == ".pptx":
            pptx(f, out, [3])
