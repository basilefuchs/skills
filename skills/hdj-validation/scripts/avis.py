"""Convertit la synthèse Markdown d'un avis DIM en .docx.

Usage: python3 scripts/avis.py avis.md --projet <nom court> [--sortie sorties]

Markdown reconnu : titres #, ## et ###, paragraphes, listes « - », tableaux
« | a | b | », gras **texte**. Le reste est écrit tel quel.
"""
import argparse, json, re, unicodedata, zipfile
from pathlib import Path
from xml.sax.saxutils import escape

W = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'

CONTENT_TYPES = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
<Default Extension="xml" ContentType="application/xml"/>
<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>
</Types>"""

RELS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
</Relationships>"""

DOC_RELS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>
</Relationships>"""


def style(id_, nom, taille, gras=True):
    b = "<w:b/>" if gras else ""
    return (f'<w:style w:type="paragraph" w:styleId="{id_}"><w:name w:val="{nom}"/>'
            f'<w:basedOn w:val="Normal"/><w:pPr><w:spacing w:before="240" w:after="80"/></w:pPr>'
            f'<w:rPr>{b}<w:sz w:val="{taille}"/></w:rPr></w:style>')


STYLES = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:styles {W}>'
          '<w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/>'
          '<w:sz w:val="21"/><w:lang w:val="fr-FR"/></w:rPr></w:rPrDefault></w:docDefaults>'
          '<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/>'
          '<w:pPr><w:spacing w:after="80"/></w:pPr></w:style>'
          + style("Titre1", "heading 1", 32) + style("Titre2", "heading 2", 26) + style("Titre3", "heading 3", 22)
          + '<w:style w:type="table" w:styleId="Grille"><w:name w:val="Table Grid"/><w:tblPr><w:tblBorders>'
          + "".join(f'<w:{c} w:val="single" w:sz="4" w:color="808080"/>'
                    for c in ("top", "left", "bottom", "right", "insideH", "insideV"))
          + "</w:tblBorders></w:tblPr></w:style></w:styles>")


def runs(texte, tout_gras=False):
    """Texte avec **gras** (par paires) → suite de <w:r>."""
    sortie = []
    for i, morceau in enumerate(re.split(r"\*\*(.+?)\*\*", texte)):
        if morceau:
            gras = "<w:rPr><w:b/></w:rPr>" if i % 2 or tout_gras else ""
            sortie.append(f'<w:r>{gras}<w:t xml:space="preserve">{escape(morceau.replace("`", ""))}</w:t></w:r>')
    return "".join(sortie)


def paragraphe(texte, style_id=None, puce=False):
    ppr = f'<w:pStyle w:val="{style_id}"/>' if style_id else ""
    if puce:
        ppr += '<w:ind w:left="360" w:hanging="240"/>'
        texte = "• " + texte
    return f"<w:p><w:pPr>{ppr}</w:pPr>{runs(texte)}</w:p>"


LARGEUR = 9638  # largeur utile A4 en twips, marges de 2 cm


def cellules(ligne):
    ligne = ligne.strip().replace("\\|", "\0")
    if ligne.startswith("|"):
        ligne = ligne[1:]
    if ligne.endswith("|"):
        ligne = ligne[:-1]
    return [c.strip().replace("\0", "|") for c in ligne.split("|")]


def tableau(lignes):
    rangs = [cellules(l) for l in lignes]
    rangs = [r for r in rangs if not all(re.fullmatch(r":?-+:?", x) for x in r)]
    n = len(rangs[0])
    w = LARGEUR // n
    xml = ['<w:tbl><w:tblPr><w:tblStyle w:val="Grille"/><w:tblW w:w="5000" w:type="pct"/></w:tblPr>',
           "<w:tblGrid>" + f'<w:gridCol w:w="{w}"/>' * n + "</w:tblGrid>"]
    for i, rang in enumerate(rangs):
        rang = (rang + [""] * n)[:n]
        xml.append("<w:tr>")
        for c in rang:
            xml.append(f'<w:tc><w:tcPr><w:tcW w:w="{w}" w:type="dxa"/></w:tcPr><w:p>{runs(c, i == 0)}</w:p></w:tc>')
        xml.append("</w:tr>")
    xml.append("</w:tbl><w:p/>")
    return "".join(xml)


def corps(markdown):
    blocs, table = [], []
    for ligne in markdown.splitlines() + [""]:
        if ligne.lstrip().startswith("|"):
            table.append(ligne)
            continue
        if table:
            blocs.append(tableau(table))
            table = []
        m = re.match(r"(#{1,3})\s+(.*)", ligne)
        if m:
            blocs.append(paragraphe(m.group(2), f"Titre{len(m.group(1))}"))
        elif re.match(r"\s*[-*]\s+", ligne):
            blocs.append(paragraphe(re.sub(r"\s*[-*]\s+", "", ligne, count=1), puce=True))
        elif ligne.strip():
            blocs.append(paragraphe(ligne.strip()))
    return (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:document {W}><w:body>'
            + "".join(blocs) + '<w:sectPr><w:pgSz w:w="11906" w:h="16838"/>'
            '<w:pgMar w:top="1134" w:right="1134" w:bottom="1134" w:left="1134" w:header="709" w:footer="709" w:gutter="0"/>'
            "</w:sectPr></w:body></w:document>")


def slug(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode()
    return re.sub(r"[^A-Za-z0-9]+", "-", s).strip("-")[:40] or "sans-nom"


def ecrire(markdown, projet, sortie):
    chemin = Path(sortie) / f"Avis_HJ_{slug(projet)}.docx"
    chemin.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(chemin, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", CONTENT_TYPES)
        z.writestr("_rels/.rels", RELS)
        z.writestr("word/_rels/document.xml.rels", DOC_RELS)
        z.writestr("word/styles.xml", STYLES)
        z.writestr("word/document.xml", corps(markdown))
    return chemin


def main():
    parser = argparse.ArgumentParser(description="Convertit la synthèse Markdown d'un avis DIM en .docx.")
    parser.add_argument("markdown")
    parser.add_argument("--projet", required=True)
    parser.add_argument("--sortie", default="sorties")
    args = parser.parse_args()
    source = Path(args.markdown)
    if not source.is_file():
        parser.error(f"fichier introuvable : {source}")
    chemin = ecrire(source.read_text(encoding="utf8"), args.projet, args.sortie)
    print(json.dumps({"fichier": str(chemin)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
