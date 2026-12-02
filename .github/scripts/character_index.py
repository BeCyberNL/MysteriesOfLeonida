"""Build the character index: trivia/characters/INDEX.md.

Each character gets a row: who they are, how they tie to the others, their profile page, and every file of the
notebook that mentions them (found by name, so the index stays current: run this after each write-up).

    python .github/scripts/character_index.py                 # English, in this notebook
    python .github/scripts/character_index.py nl <i18n/nl>    # a translation, from that folder's own files
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LANG = sys.argv[1] if len(sys.argv) > 1 else "en"
BASE = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT
OUT = BASE / "trivia/characters/INDEX.md"
SCAN = ["mysteries", "theories", "claims", "trivia/characters", "trivia/places", "trivia/monuments", "trivia/collectibles"]

T = {
 "en": dict(title="Character index", intro="Everyone who matters to the mysteries, how they tie to each other, and every file of this notebook that mentions them. The \"Mentioned in\" column is built from the files by name, so it follows the notebook as it grows. Grades are on the pages themselves.",
            cols=("Character", "Who", "Ties", "Mentioned in"), page="page", more="and {n} more", none="—",
            groups=("The circle and its world", "The protagonists and their crew", "Seers, believers and witnesses", "Ghosts and old stories")),
 "nl": dict(title="Personage-index", intro="Iedereen die ertoe doet voor de mysteries, hoe ze met elkaar verbonden zijn, en elk bestand van dit notitieboek dat hen noemt. De kolom \"Genoemd in\" wordt op naam uit de bestanden opgebouwd, zodat ze het notitieboek volgt terwijl het groeit. De beoordelingen staan op de pagina's zelf.",
            cols=("Personage", "Wie", "Verbanden", "Genoemd in"), page="pagina", more="en nog {n}", none="—",
            groups=("De kring en zijn wereld", "De hoofdpersonen en hun crew", "Zieners, gelovigen en getuigen", "Geesten en oude verhalen")),
 "fr": dict(title="Index des personnages", intro="Tous ceux qui comptent pour les mystères, leurs liens entre eux, et chaque fichier de ce carnet qui les mentionne. La colonne « Mentionné dans » est construite à partir des fichiers, par le nom, et suit donc le carnet à mesure qu'il grandit. Les grades figurent sur les pages elles-mêmes.",
            cols=("Personnage", "Qui", "Liens", "Mentionné dans"), page="page", more="et {n} de plus", none="—",
            groups=("Le cercle et son monde", "Les protagonistes et leur équipe", "Voyants, croyants et témoins", "Fantômes et vieilles histoires")),
}[LANG]

# (group, name, page, pattern, {lang: (who, ties)})
C = [
 (0, "Andrew Node", "andrew-node.md", r"\bAndrew Node\b|\bNode's\b|\bNode\b", {
  "en": ("Tech billionaire accused of cloning people", "Masked guest in the Evergreen film; chats with Zanda Burg; Dr. Merle's enemy"),
  "nl": ("Techmiljardair die ervan beschuldigd wordt mensen te klonen", "Gemaskerde gast in de film van Evergreen; chat met Zanda Burg; vijand van Dr. Merle"),
  "fr": ("Milliardaire de la tech accusé de cloner des gens", "Invité masqué du film d'Evergreen ; discute avec Zanda Burg ; ennemi du Dr Merle")}),
 (0, "Camila Fuentes", "camila-fuentes.md", r"\bCamila\b|\bCamilla\b", {
  "en": ("State senator", "Masked guest in the Evergreen film; on the Otaria's log; Dante Fresh was her first manager"),
  "nl": ("Senator van de staat", "Gemaskerde gast in de film van Evergreen; in het logboek van de Otaria; Dante Fresh was haar eerste manager"),
  "fr": ("Sénatrice de l'État", "Invitée masquée du film d'Evergreen ; dans le registre de l'Otaria ; Dante Fresh fut son premier manager")}),
 (0, "Giorgio Gallo", "giorgio-gallo.md", r"\bGallo\b|\bGigi\b", {
  "en": ("Bilgeco shipping magnate", "Likely masked guest; his tower and the Otaria share the busts; Mattia's boss"),
  "nl": ("Rederijmagnaat van Bilgeco", "Waarschijnlijk gemaskerde gast; zijn toren en de Otaria delen de bustes; de baas van Mattia"),
  "fr": ("Armateur de Bilgeco", "Probable invité masqué ; sa tour et l'Otaria partagent les bustes ; le patron de Mattia")}),
 (0, "Dante Fresh", "dante-fresh.md", r"\bDante\b|\bMorris\b", {
  "en": ("Musician and party host", "Masked guest (his wardrobe wears Morris's head); Camila's first manager; on the Otaria's log"),
  "nl": ("Muzikant en feestgastheer", "Gemaskerde gast (zijn garderobe draagt het hoofd van Morris); eerste manager van Camila; in het logboek van de Otaria"),
  "fr": ("Musicien et organisateur de fêtes", "Invité masqué (sa garde-robe porte la tête de Morris) ; premier manager de Camila ; dans le registre de l'Otaria")}),
 (0, "Donatello Lambrini", "donatello-lambrini.md", r"\bLambrini\b|\bDonatello\b", {
  "en": ("Award-winning actor", "Masked guest; on the Otaria's log"),
  "nl": ("Bekroonde acteur", "Gemaskerde gast; in het logboek van de Otaria"),
  "fr": ("Acteur primé", "Invité masqué ; dans le registre de l'Otaria")}),
 (0, "Gil Reynolds", "gil-reynolds.md", r"\bGil Reynolds\b|\bReynolds\b|\bGanymedeGil\b", {
  "en": ("Porn entrepreneur, Booty Bang", "Masked guest; may have shot the film"),
  "nl": ("Porno-ondernemer, Booty Bang", "Gemaskerde gast; heeft de film misschien gedraaid"),
  "fr": ("Entrepreneur du porno, Booty Bang", "Invité masqué ; a peut-être tourné le film")}),
 (0, "Zanda Burg", "zanda-burg.md", r"\bBurg\b", {
  "en": ("CEO of Burg Industries", "Facility 1 and the meteorites; asks Node for another copy of himself"),
  "nl": ("CEO van Burg Industries", "Facility 1 en de meteorieten; vraagt Node om nog een kopie van zichzelf"),
  "fr": ("PDG de Burg Industries", "Facility 1 et les météorites ; demande à Node une autre copie de lui-même")}),
 (0, "Marcus Fielding", "marcus-fielding.md", r"\bFielding\b", {
  "en": ("Author of the glyph chart email", "His chart at the Poppers store opens the Four Horsemen code"),
  "nl": ("Schrijver van de e-mail met de glyphtabel", "Zijn tabel in de Poppers-winkel opent de code van de vier ruiters"),
  "fr": ("Auteur de l'e-mail au tableau des glyphes", "Son tableau au magasin Poppers ouvre le code des Quatre Cavaliers")}),
 (0, "Dr. Merle", "dr-merle.md", r"\bMerle\b", {
  "en": ("Leader of the NoFlushers", "Fights Node; his chamber, Project Remus and the Frampton bunker"),
  "nl": ("Leider van de NoFlushers", "Strijdt tegen Node; zijn kamer, Project Remus en de bunker op Frampton"),
  "fr": ("Chef des NoFlushers", "Combat Node ; sa cuve, Project Remus et le bunker de Frampton")}),
 (0, "Mattia Tauro", "mattia-tauro.md", r"\bMattia\b", {
  "en": ("Kat's boyfriend, yacht party host", "Works for Gallo; takes Jason and Lucia onto the Otaria"),
  "nl": ("Vriendje van Kat, gastheer van jachtfeesten", "Werkt voor Gallo; neemt Jason en Lucia mee aan boord van de Otaria"),
  "fr": ("Petit ami de Kat, hôte de fêtes sur un yacht", "Travaille pour Gallo ; emmène Jason et Lucia à bord de l'Otaria")}),
 (0, "President Russo and José Bermúdez", "president-russo-and-bermudez.md", r"\bRusso\b|\bBerm[uú]dez\b", {
  "en": ("The president shot in 1965, and the man behind Project Rumba", "The Russo bunkers; 11.21; Camila's Cuba"),
  "nl": ("De in 1965 neergeschoten president, en de man achter Project Rumba", "De bunkers van Russo; 11.21; het Cuba van Camila"),
  "fr": ("Le président abattu en 1965, et l'homme derrière Project Rumba", "Les bunkers de Russo ; 11.21 ; la Cuba de Camila")}),
 (1, "Jason Duval", "jason-duval.md", r"\bJason\b", {
  "en": ("Protagonist", "\"JD\" on the Tallaloko Knife; a body place in the Frampton bunker; Bret's army buddy"),
  "nl": ("Hoofdpersoon", "\"JD\" op het Tallaloko-mes; een plek voor zijn lichaam in de bunker op Frampton; legermaat van Bret"),
  "fr": ("Protagoniste", "« JD » sur le couteau de Tallaloko ; une place pour son corps dans le bunker de Frampton ; camarade d'armée de Bret")}),
 (1, "Lucia Caminos", "lucia-caminos.md", r"\bLucia\b", {
  "en": ("Protagonist", "Photographs the Otaria's log for Cal; a body place in the Frampton bunker"),
  "nl": ("Hoofdpersoon", "Fotografeert het logboek van de Otaria voor Cal; een plek voor haar lichaam in de bunker op Frampton"),
  "fr": ("Protagoniste", "Photographie le registre de l'Otaria pour Cal ; une place pour son corps dans le bunker de Frampton")}),
 (1, "Cal Hampton", "cal-hampton.md", r"\bCal\b|\bCal's\b", {
  "en": ("Jason's conspiracy-minded friend", "Asks for yacht logs; opens the hard drive at the end; talks of SERA's citizens"),
  "nl": ("Jasons vriend met complottheorieën", "Vraagt om jachtlogboeken; opent aan het eind de harde schijf; heeft het over de burgers van SERA"),
  "fr": ("L'ami complotiste de Jason", "Demande les registres des yachts ; ouvre le disque dur à la fin ; parle des citoyens de SERA")}),
 (1, "Raul Bautista", "raul-bautista.md", r"\bRaul\b", {
  "en": ("Heist planner on a houseboat", "Says Mattia worked for Gallo; his houseboat is the Otaria's twin"),
  "nl": ("Overvalplanner op een woonboot", "Zegt dat Mattia voor Gallo werkte; zijn woonboot is de tweeling van de Otaria"),
  "fr": ("Planificateur de braquages sur une péniche", "Dit que Mattia travaillait pour Gallo ; sa péniche est la jumelle de l'Otaria")}),
 (1, "Bret Vogel", "bret-vogel.md", r"\bVogel\b|\bBret\b", {
  "en": ("Jason's army buddy near Mount Kalaga", "Holds the animal-sacrifice permit; lives by Lake Tallaloko"),
  "nl": ("Legermaat van Jason bij Mount Kalaga", "Heeft de vergunning voor dierenoffers; woont bij Lake Tallaloko"),
  "fr": ("Camarade d'armée de Jason près du Mount Kalaga", "Détient le permis pour les sacrifices d'animaux ; vit près de Lake Tallaloko")}),
 (1, "Brian and Lori Heder", "brian-and-lori-heder.md", r"\bHeder\b|\bBrian\b", {
  "en": ("Keys boatyard bosses", "Jason's first employers"),
  "nl": ("Bazen van de scheepswerf in de Keys", "De eerste werkgevers van Jason"),
  "fr": ("Patrons du chantier naval des Keys", "Les premiers employeurs de Jason")}),
 (2, "Rita the Psychic", "rita-the-psychic.md", r"\bRita\b", {
  "en": ("Tarot reader in Grayson", "Comments on your missions; beside the realtor's office of the seal"),
  "nl": ("Tarotlezer in Grayson", "Geeft commentaar op je missies; naast het makelaarskantoor van het zegel"),
  "fr": ("Tireuse de tarot à Grayson", "Commente vos missions ; à côté du bureau de l'agent immobilier du sceau")}),
 (2, "Scarlet Sun", "scarlet-sun.md", r"\bScarlet Sun\b", {
  "en": ("Travelling aura reader in Grayson", "Looks into the camera; tied to the seal's door by one player"),
  "nl": ("Rondreizende aura-lezer in Grayson", "Kijkt in de camera; door één speler aan de deur van het zegel gekoppeld"),
  "fr": ("Lectrice d'aura itinérante à Grayson", "Regarde la caméra ; liée à la porte du sceau par un joueur")}),
 (2, "Andrew the Hollow Earther", "andrew-the-hollow-earther.md", r"Hollow Earth", {
  "en": ("Digger at Emerald Springs", "The hollow-earth strand; not Andrew Node"),
  "nl": ("Graver in Emerald Springs", "De lijn van de holle aarde; niet Andrew Node"),
  "fr": ("Creuseur à Emerald Springs", "Le fil de la Terre creuse ; pas Andrew Node")}),
 (2, "A. Majuelo and P. Jermaine", "firewatch-personnel.md", r"\bMajuelo\b|\bJermaine\b|Gliding Man|gliding man", {
  "en": ("Kalaga fire watchers", "Their logbooks: lights over Moreau Tower and the gliding man"),
  "nl": ("Brandwachters van Kalaga", "Hun logboeken: lichten boven Moreau Tower en de zwevende man"),
  "fr": ("Guetteurs d'incendie du Kalaga", "Leurs registres : des lumières au-dessus de Moreau Tower et l'homme qui plane")}),
 (2, "Max Manhours Bro", None, r"Max Manhours", {
  "en": ("The last man alive on Belpoint", "The drug island's survivor, the lobster shack man"),
  "nl": ("De laatste levende man op Belpoint", "De overlevende van het drugseiland, de man van de kreeftenhut"),
  "fr": ("Le dernier homme en vie sur Belpoint", "Le survivant de l'île de la drogue, l'homme de la cabane à homards")}),
 (3, "Godfrey Asher and Frank Pudney", "lighthouse-keepers.md", r"\bPudney\b|\bAsher\b", {
  "en": ("1909 St. Lucia Lighthouse keepers", "The ghost ship and the lighthouse ghosts"),
  "nl": ("Vuurtorenwachters van St. Lucia in 1909", "Het spookschip en de spoken van de vuurtoren"),
  "fr": ("Gardiens du phare de St. Lucia en 1909", "Le vaisseau fantôme et les fantômes du phare")}),
 (3, "Martha Washington and Lyle McKenzie", "leonida-lovebirds.md", r"Lovebirds|\bMcKenzie\b", {
  "en": ("The Leonida Lovebirds", "Their cabin's fireplace is one of the six hidden secrets"),
  "nl": ("De Leonida Lovebirds", "De haard van hun hut is een van de zes verborgen geheimen"),
  "fr": ("Les Leonida Lovebirds", "La cheminée de leur cabane est l'un des six secrets cachés")}),
 (3, "Alvan West", None, r"\bAlvan West\b", {
  "en": ("Killer in the Port Gellhorn mine chain", "The Port Gellhorn killings"),
  "nl": ("Moordenaar in de mijnketen van Port Gellhorn", "De moorden in Port Gellhorn"),
  "fr": ("Tueur de la chaîne de la mine de Port Gellhorn", "Les meurtres de Port Gellhorn")}),
]


def title_of(p):
    for line in p.read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return p.stem


files = []                               # found in the English notebook, so every translation links the same files
for d in SCAN:
    for p in sorted((ROOT / d).rglob("*.md")):
        if p.name in ("INDEX.md", "README.md") and d == "trivia/characters":
            continue
        files.append(p)
text = {p: p.read_text(encoding="utf-8") for p in files}

out = [f"# {T['title']}", "", T["intro"], ""]
for g, gname in enumerate(T["groups"]):
    out += [f"## {gname}", "", "| " + " | ".join(T["cols"]) + " |", "|---|---|---|---|"]
    for grp, name, page, pat, words in C:
        if grp != g:
            continue
        who, ties = words[LANG]
        rx = re.compile(pat)
        own = (ROOT / "trivia/characters" / page) if page else None
        hits = sorted(((len(rx.findall(text[p])), p) for p in files if p != own and rx.search(text[p])), key=lambda t: (-t[0], str(t[1])))
        links = []
        for _, p in hits[:8]:
            rel = p.relative_to(ROOT)
            shown = BASE / rel if (BASE / rel).exists() else p
            links.append(f"[{title_of(shown)}]({Path('../..', rel).as_posix()})")
        if len(hits) > 8:
            links.append(T["more"].format(n=len(hits) - 8))
        label = f"[{name}]({page})" if page and own.exists() else name   # names stay as the game spells them
        out.append(f"| {label} | {who} | {ties} | {', '.join(links) or T['none']} |")
    out.append("")
OUT.write_text("\n".join(out), encoding="utf-8")
print(OUT, sum(1 for c in C), "characters")
