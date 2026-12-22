#!/usr/bin/env python3
"""Fabrique une version personnalisée d'une police (.ttf ou .otf).

Par défaut, la police de départ est Sour Gummy (licence OFL, téléchargée depuis le dépôt Google Fonts).
Pour une autre police, donne son fichier avec --font.

Réglages (hauteur et espace en % de la taille de la lettre) :
  --tilt     inclinaison en degrés ; négatif = sens inverse (défaut 8)
  --height   hauteur en % ; négatif = sens inverse (défaut 2.5)
  --spacing  espace entre lettres en % (défaut 1)
  --font     fichier de police de départ (.ttf ou .otf) ; sinon Sour Gummy
  --name     nom de la nouvelle police (défaut : nom de la police d'origine + « Funny »)

Règles fixes (validées pour Sour Gummy) :
  - une lettre sur deux penche d'un côté, l'autre de l'autre (selon sa place dans l'alphabet)
  - B et K montent ; F M N P Q R S V W X Y descendent ; les autres restent en place
  - chaque lettre tourne autour de son centre, puis son point le plus bas est posé sur la ligne de base
"""
import argparse, math, os, shutil, sys, tempfile, urllib.request

VARIABLE_URL = ("https://raw.githubusercontent.com/google/fonts/main/ofl/sourgummy/"
                "SourGummy%5Bwdth,wght%5D.ttf")
OFL_URL = "https://raw.githubusercontent.com/google/fonts/main/ofl/sourgummy/OFL.txt"
MONTEE = {"B", "K"}
DESCENTE = {"F", "M", "N", "P", "Q", "R", "S", "V", "W", "X", "Y"}
HERE = os.path.dirname(os.path.abspath(__file__))


def check_dependencies():
    try:
        import fontTools  # noqa: F401
    except ImportError:
        sys.exit("Il manque la bibliothèque fonttools. Installe-la avec :\n"
                 "  python3 -m pip install fonttools\n"
                 "(si Python refuse, crée un environnement : python3 -m venv venv && "
                 "./venv/bin/pip install fonttools, puis lance le script avec ./venv/bin/python)")


def build(tilt, height, spacing, family, out_path, source_path):
    from fontTools.ttLib import TTFont
    from fontTools.pens.boundsPen import BoundsPen
    from fontTools.pens.transformPen import TransformPen
    from fontTools.pens.ttGlyphPen import TTGlyphPen
    from fontTools.pens.t2CharStringPen import T2CharStringPen
    from fontTools.misc.transform import Transform
    from fontTools.varLib import instancer

    font = TTFont(source_path)
    # auteurs d'origine (lus dans la police de départ, pas écrits en dur)
    def _nom(nid):
        r = font["name"].getDebugName(nid)
        return r or ""
    auteur_fabricant, auteur_concepteur = _nom(8), _nom(9)
    if "fvar" in font:  # police variable : on prend la graisse 700 et la chasse normale
        axes = {a.axisTag for a in font["fvar"].axes}
        loc = {}
        if "wght" in axes: loc["wght"] = 700
        if "wdth" in axes: loc["wdth"] = 100
        font = instancer.instantiateVariableFont(font, loc)

    is_cff = "CFF " in font
    upm = font["head"].unitsPerEm
    gs = font.getGlyphSet(); cmap = font.getBestCmap()
    hmtx = font["hmtx"]
    h_units = height / 100 * upm
    e_units = round(spacing / 100 * upm)
    if is_cff:
        cff = font["CFF "].cff.topDictIndex[0]
        cff_private = cff.Private
        cff_gsubrs = font["CFF "].cff.GlobalSubrs

    import unicodedata
    done = set()
    for code, gname in sorted(cmap.items()):
        # la lettre de base (sans accent) décide du sens : É suit E, ç suit C
        base = unicodedata.normalize("NFD", chr(code))[0].upper()
        if not ("A" <= base <= "Z") or len(base) != 1 or gname in done:
            continue
        done.add(gname)
        up = base
        bp = BoundsPen(gs); gs[gname].draw(bp)
        if not bp.bounds:
            continue
        x0, y0, x1, y1 = bp.bounds
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        angle = tilt if (ord(up) - 65) % 2 == 0 else -tilt
        base = Transform().translate(-cx, -cy).rotate(math.radians(angle)).translate(cx, cy)
        mb = BoundsPen(gs); gs[gname].draw(TransformPen(mb, base))
        rx0, ry0, rx1, ry1 = mb.bounds
        dy = h_units if up in MONTEE else (-h_units if up in DESCENTE else 0)
        t = base.translate(cx - (rx0 + rx1) / 2, y0 - ry0 + dy)
        adv0, lsb0 = hmtx[gname]
        if is_cff:
            pen = T2CharStringPen(adv0 + e_units, gs)
            gs[gname].draw(TransformPen(pen, t))
            cff.CharStrings[gname] = pen.getCharString(private=cff_private, globalSubrs=cff_gsubrs)
            hmtx[gname] = (adv0 + e_units, 0)
        else:
            pen = TTGlyphPen(gs)
            gs[gname].draw(TransformPen(pen, t))
            newg = pen.glyph()
            font["glyf"][gname] = newg
            newg.recalcBounds(font["glyf"])
            hmtx[gname] = (adv0 + e_units, getattr(newg, "xMin", 0))

    ps = family.replace(" ", "") + "-Regular"
    records = {1: family, 2: "Regular", 3: ps + ";modifiée avec un outil généré par Claude", 4: family + " Regular", 6: ps}
    # 16/17 : nom « famille » que Framer et Font Book lisent en premier. Sans eux, ils affichent « Sour Gummy ».
    # Mention de modification : c'est un outil créé par Estelle qui a fait la modification.
    mention = "modifiée avec un outil conçu par Estelle Specque, généré par Claude"
    records.update({8: f"{auteur_fabricant}, {mention}" if auteur_fabricant else mention,
                    9: f"{auteur_concepteur}, {mention}" if auteur_concepteur else mention,
                    16: family, 17: "Regular"})
    # On efface d'abord toutes les versions (y compris les langues autres que l'anglais,
    # que Font Book affiche en français : c'est là que restait « Sour Gummy » / « Noir »).
    for nid in (1, 2, 4, 6, 8, 9, 16, 17, 25):
        font["name"].removeNames(nameID=nid)
    for nid, val in records.items():
        font["name"].setName(val, nid, 3, 1, 0x409)
        font["name"].setName(val, nid, 1, 0, 0)
    font.save(out_path)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--tilt", type=float, default=8.0)
    p.add_argument("--height", type=float, default=2.5)
    p.add_argument("--spacing", type=float, default=1.0)
    p.add_argument("--font", default=None, help="police de départ (.ttf ou .otf)")
    p.add_argument("--name", default=None, help="nom de la police (défaut : nom de la police d'origine + « Funny »)")
    p.add_argument("--out", default=None, help="dossier de sortie (défaut : dossier courant)")
    a = p.parse_args()
    check_dependencies()

    out_dir = os.path.abspath(a.out or os.getcwd())
    os.makedirs(out_dir, exist_ok=True)
    ext = ".ttf"
    if a.font and a.font.lower().endswith(".otf"):
        ext = ".otf"

    with tempfile.TemporaryDirectory() as tmp:
        if a.font:
            src = os.path.abspath(a.font)
        else:
            src = os.path.join(tmp, "SourGummy-variable.ttf")
            print("Téléchargement de Sour Gummy (dépôt officiel Google Fonts)…")
            urllib.request.urlretrieve(VARIABLE_URL, src)
        if not a.name:
            from fontTools.ttLib import TTFont
            # nom de famille sans le style (« Sour Gummy », pas « Sour Gummy Black »)
            nom = TTFont(src)["name"]
            origine = nom.getDebugName(16) or nom.getDebugName(1) or "Police"
            a.name = origine + " Funny"
        out_path = os.path.join(out_dir, a.name.replace(" ", "") + ext)
        build(a.tilt, a.height, a.spacing, a.name, out_path, src)

    ofl = os.path.join(HERE, "..", "assets", "OFL.txt")
    if not a.font:
        shutil.copy(ofl, os.path.join(out_dir, "OFL.txt"))
    print(f"Police créée : {out_path}")
    if not a.font:
        print("Garde OFL.txt à côté de la police quand tu la partages.")
    else:
        print("Vérifie d'abord que la licence de la police de départ autorise la modification et le partage.")


if __name__ == "__main__":
    main()
