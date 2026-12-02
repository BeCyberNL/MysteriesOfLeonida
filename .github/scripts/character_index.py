"""Build the character index at the end of trivia/characters/README.md.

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
OUT = BASE / "trivia/characters/README.md"   # the index replaces everything from its own heading down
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
  "en": ("Porn entrepreneur, Booty Bang", "Masked guest; may have shot the film; the man in the red shirt on the film's yacht"),
  "nl": ("Porno-ondernemer, Booty Bang", "Gemaskerde gast; heeft de film misschien gedraaid; de man in het rode hemd op het jacht in de film"),
  "fr": ("Entrepreneur du porno, Booty Bang", "Invité masqué ; a peut-être tourné le film ; l'homme à la chemise rouge sur le yacht du film")}),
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
 (0, "President Joe S. Russo", "president-russo.md", r"\bRusso\b(?!'s Bunkers)", {
  "en": ("The president shot in 1965", "The Russo bunkers; Project Rumba; 11.21; Camila's Cuba"),
  "nl": ("De in 1965 neergeschoten president", "De bunkers van Russo; Project Rumba; 11.21; het Cuba van Camila"),
  "fr": ("Le président abattu en 1965", "Les bunkers de Russo ; Project Rumba ; 11.21 ; la Cuba de Camila")}),
 (0, "José Bermúdez", "jose-bermudez.md", r"\bBerm[uú]dez\b|\bTrogon\b", {
  "en": ("Blamed for Russo's killing; Agent Trogon", "Confesses to the killing; the IAA's dossier names him Agent Trogon"),
  "nl": ("Kreeg de schuld van de moord op Russo; Agent Trogon", "Bekent de moord; het dossier van de IAA noemt hem Agent Trogon"),
  "fr": ("Accusé du meurtre de Russo ; l'agent Trogon", "Avoue le meurtre ; le dossier de l'IAA l'appelle l'agent Trogon")}),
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
 (1, "Brian Heder", "brian-heder.md", r"\bBrian\b", {
  "en": ("Keys boatyard boss and drug runner", "Jason's boss and one of his first employers; with Lori"),
  "nl": ("Baas van de werf in de Keys en drugssmokkelaar", "De baas van Jason en een van zijn eerste werkgevers; met Lori"),
  "fr": ("Patron du chantier naval des Keys et trafiquant", "Le patron de Jason et l'un de ses premiers employeurs ; avec Lori")}),
 (1, "Lori Heder", "lori-heder.md", r"\bLori\b", {
  "en": ("Works at the Keys boatyard", "Brian Heder's partner at the boat yard"),
  "nl": ("Werkt op de werf in de Keys", "De partner van Brian Heder op de werf"),
  "fr": ("Travaille au chantier naval des Keys", "La partenaire de Brian Heder au chantier naval")}),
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

out = [f"## {T['title']}", "", T["intro"], ""]
for g, gname in enumerate(T["groups"]):
    out += [f"### {gname}", "", "| " + " | ".join(T["cols"]) + " |", "|---|---|---|---|"]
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
# ------------------------------------------------------------------ other named characters
# Every other character the game's files name: the library list's confirmed rows (its own "What" column, in the
# page's language) and the named character models that list does not have. Groups and gangs are left out.
O = {
 "en": dict(head="Other named characters", intro="Everyone else the game's files name, with what little is known so far. Most have no part in a mystery yet; when one turns up in a file of this notebook, the last column shows it.",
            cols=("Character", "What we know", "Mentioned in"), model="A named character in the game's files"),
 "nl": dict(head="Andere personages met een naam", intro="Iedereen die de bestanden van de game verder bij naam noemen, met het weinige dat tot nu toe bekend is. De meesten spelen nog geen rol in een mysterie; duikt er een op in een bestand van dit notitieboek, dan toont de laatste kolom dat.",
            cols=("Personage", "Wat we weten", "Genoemd in"), model="Een personage met een naam in de bestanden van de game"),
 "fr": dict(head="Autres personnages nommés", intro="Tous les autres personnages que nomment les fichiers du jeu, avec le peu que l'on sait pour l'instant. La plupart n'ont encore aucun rôle dans un mystère ; quand l'un d'eux apparaît dans un fichier de ce carnet, la dernière colonne l'indique.",
            cols=("Personnage", "Ce que l'on sait", "Mentionné dans"), model="Un personnage nommé dans les fichiers du jeu"),
}[LANG]
GROUP_WORDS = ("Gang or group", "Bende of groep", "Gang ou groupe")

# Named character models the library list lacks: (name, {lang: what} or None for the plain line)
MODELS = [
 ("Ali", None), ("Annabelle", None),
 ("Aunt Tee", {
   "en": "An old woman in the game's text; she calls for Raymond to take her to the bathroom",
   "nl": "Een oude vrouw in de tekst van de game; ze roept Raymond om haar naar de wc te brengen",
   "fr": "Une vieille femme dans le texte du jeu ; elle appelle Raymond pour qu'il l'emmène aux toilettes"}), ("Artim", None), ("Bailey", None), ("Benedict Halifax", None), ("Bledar", None),
 ("Boobie Ike", None), ("Briana", None), ("Bush", None), ("Castro", None), ("Cerise", None), ("César Navarro", None),
 ("Chester", None), ("Danny", None), ("Dardan", {
   "en": "A bald, bearded enforcer in the game's text, who escorts people where they are told to go (\"Just listen to Dardan\")",
   "nl": "Een kale, bebaarde handhaver in de tekst van de game, die mensen begeleidt waar ze naartoe moeten (\"Just listen to Dardan\")",
   "fr": "Un homme de main chauve et barbu dans le texte du jeu, qui escorte les gens là où on leur dit d'aller (« Just listen to Dardan »)"}),
 ("Darianna", None), ("DJ Tipdollaz", None), ("Davy", {
   "en": "Known to players as The Joker: purple hair and a tattooed face, seen in a police mugshot on the news",
   "nl": "Bij spelers bekend als The Joker: paars haar en een getatoeëerd gezicht, te zien op een politiefoto in het nieuws",
   "fr": "Connu des joueurs sous le nom de The Joker : cheveux violets et visage tatoué, vu sur une photo d'identité judiciaire aux informations"}),
 ("Jeff", {
   "en": "One of the Dodos Rising eco activists (players call him Dodo Jeff); the game's text has lines to him (\"Aren't you supposed to be zen?\")",
   "nl": "Een van de milieuactivisten van Dodos Rising (spelers noemen hem Dodo Jeff); de tekst van de game spreekt hem aan (\"Aren't you supposed to be zen?\")",
   "fr": "L'un des militants écologistes de Dodos Rising (les joueurs l'appellent Dodo Jeff) ; le texte du jeu s'adresse à lui (« Aren't you supposed to be zen? »)"}),
 ("Dolores", {
   "en": "Jason's pet corn snake; she survives the fire at his Key Lento house and nests under the back stairs (\"Headin' out... feed Dolores\")",
   "nl": "Jasons huisslang, een korenslang; ze overleeft de brand in zijn huis in Key Lento en nestelt onder de achtertrap (\"Headin' out... feed Dolores\")",
   "fr": "Le serpent des blés de Jason ; elle survit à l'incendie de sa maison de Key Lento et fait son nid sous l'escalier de derrière (« Headin' out... feed Dolores »)"}),
 ("Don Percival", {
   "en": "A billionaire named once in the game (\"Don Percival is a shady fuckin' dude\", said about Spec Ops work); in GTA V he runs Merryweather Security. Not seen in the projector film",
   "nl": "Een miljardair die één keer in de game wordt genoemd (\"Don Percival is a shady fuckin' dude\", over Spec Ops-werk); in GTA V leidt hij Merryweather Security. Niet te zien in de projectorfilm",
   "fr": "Un milliardaire cité une fois dans le jeu (« Don Percival is a shady fuckin' dude », à propos d'un travail de Spec Ops) ; dans GTA V, il dirige Merryweather Security. Absent du film du projecteur"}),
 ("Dr. Bill", {
   "en": "A doctor in the game's text who is carried in a car trunk in one mission (\"Get Dr. Bill out of the trunk\"); players give his full name as William Howard",
   "nl": "Een dokter in de tekst van de game die in een missie in een kofferbak wordt vervoerd (\"Get Dr. Bill out of the trunk\"); spelers noemen zijn volledige naam William Howard",
   "fr": "Un médecin dans le texte du jeu, transporté dans un coffre de voiture lors d'une mission (« Get Dr. Bill out of the trunk ») ; les joueurs lui donnent le nom complet de William Howard"}),
 ("Dumpster Lawyer", {
   "en": "A lawyer in a grey suit and bow tie who lives in a dumpster (also called Dumpster Man); the name is not in the game's readable text",
   "nl": "Een advocaat in grijs pak met vlinderdas die in een afvalcontainer woont (ook Dumpster Man genoemd); de naam staat niet in de leesbare tekst van de game",
   "fr": "Un avocat en costume gris et nœud papillon qui vit dans une benne à ordures (aussi appelé Dumpster Man) ; le nom n'est pas dans le texte lisible du jeu"}),
 ("Dave Norton", {
   "en": "The FIB agent from GTA V; players report a voice role in GTA VI, but his name is not in the game's readable text, and where he is heard is not known yet",
   "nl": "De FIB-agent uit GTA V; spelers melden een stemrol in GTA VI, maar zijn naam staat niet in de leesbare tekst van de game, en waar hij te horen is, is nog niet bekend",
   "fr": "L'agent du FIB de GTA V ; des joueurs signalent un rôle vocal dans GTA VI, mais son nom n'est pas dans le texte lisible du jeu, et l'endroit où on l'entend n'est pas encore connu"}),
 ("Dook", None), ("Doug", None),
 ("Dr. Ray D'Angelo", None), ("Dylan Mac", None), ("Emelda", None), ("Erjon", None), ("Fabi", {
   "en": "Kat's friend at Mattia's yacht party", "nl": "Vriendin van Kat op het jachtfeest van Mattia", "fr": "Amie de Kat à la fête de Mattia sur le yacht"}),
 ("Fabien Larouche", None), ("Gustavo Herrera", None), ("Iris", None), ("Isabella", None), ("Jack Howitzer", {
   "en": "An action-movie star from earlier GTA games, only named in this one (\"Everybody thinks they're Jack fuckin' Howitzer\", \"Why do you look like a Jack Howitzer movie?\")",
   "nl": "Een actiefilmster uit eerdere GTA-games, in deze game alleen genoemd (\"Everybody thinks they're Jack fuckin' Howitzer\", \"Why do you look like a Jack Howitzer movie?\")",
   "fr": "Une star de films d'action des GTA précédents, seulement citée dans celui-ci (« Everybody thinks they're Jack fuckin' Howitzer », « Why do you look like a Jack Howitzer movie? »)"}),
 ("Jalen \"J-Wang\" Wang", {
   "en": "Goes by J-Wang (\"Yo, I'm Jalen, J-Wang\"); posts the \"J-Wang Journey\" for his followers",
   "nl": "Noemt zich J-Wang (\"Yo, I'm Jalen, J-Wang\"); post de \"J-Wang Journey\" voor zijn volgers",
   "fr": "Se fait appeler J-Wang (« Yo, I'm Jalen, J-Wang ») ; publie le « J-Wang Journey » pour ses abonnés"}),
 ("Jumbo", {
   "en": "An alligator in the game's text (\"Oh, shit! No Jumbo! Bad Jumbo!\")",
   "nl": "Een alligator in de tekst van de game (\"Oh, shit! No Jumbo! Bad Jumbo!\")",
   "fr": "Un alligator dans le texte du jeu (« Oh, shit! No Jumbo! Bad Jumbo! »)"}),
 ("Jada Watts", None), ("Jasir", None),
 ("Jaylah", None), ("Justin Tipman", None), ("Kai", None), ("Kent Paul", {
   "en": "Shares his name with Kent Paul of GTA: Vice City", "nl": "Deelt zijn naam met Kent Paul uit GTA: Vice City", "fr": "Porte le nom de Kent Paul de GTA: Vice City"}),
 ("Kenton Rees", {
   "en": "Buyer of the Belpoint meteorite", "nl": "Koper van de meteoriet van Belpoint", "fr": "Acheteur de la météorite de Belpoint"}),
 ("KD", {
   "en": "A VIP at the club, a friend of Lucia's circle; the game warns that he \"can get a little desperate\"",
   "nl": "Een VIP in de club, uit de vriendenkring van Lucia; de game waarschuwt dat hij \"can get a little desperate\"",
   "fr": "Un VIP du club, de l'entourage de Lucia ; le jeu prévient qu'il « can get a little desperate »"}),
 ("Lance Vance", {
   "en": "Tommy Vercetti's partner in GTA: Vice City; no appearance or mention in GTA VI is known yet",
   "nl": "De partner van Tommy Vercetti in GTA: Vice City; een verschijning of vermelding in GTA VI is nog niet bekend",
   "fr": "Le partenaire de Tommy Vercetti dans GTA: Vice City ; aucune apparition ni mention dans GTA VI n'est encore connue"}),
 ("Macca", {
   "en": "Macca the Gator: a pink alligator mascot in sunglasses, on merchandise; players report small Macca figures hidden around the map",
   "nl": "Macca the Gator: een roze alligatormascotte met zonnebril, op merchandise; spelers melden kleine Macca-beeldjes verstopt op de kaart",
   "fr": "Macca the Gator : une mascotte d'alligator rose à lunettes de soleil, sur des produits dérivés ; des joueurs signalent de petites figurines de Macca cachées sur la carte"}),
 ("LaVaughn", None), ("Levi", None), ("Lorena Caminos", {
   "en": "Lucia's Tía Lorena, who was given custody of Lucia's son Tommy (\"the court will be giving custody of the child to her aunt\") and sends Lucia pictures of him",
   "nl": "Lucia's Tía Lorena, die de voogdij kreeg over Lucia's zoon Tommy (\"the court will be giving custody of the child to her aunt\") en Lucia foto's van hem stuurt",
   "fr": "La Tía Lorena de Lucia, à qui la garde de son fils Tommy a été confiée (« the court will be giving custody of the child to her aunt ») et qui envoie à Lucia des photos de lui"}),
 ("Lucia's father", {
   "en": "Lucia's father", "nl": "De vader van Lucia", "fr": "Le père de Lucia"}),
 ("Mam Matthews", None), ("Manuel", None), ("Marco", None), ("Mario the Dancer", {
   "en": "Mitico Mario, an exotic dancer famous for his outrageous shows (@MiticoMario on the game's social feed)",
   "nl": "Mitico Mario, een exotische danser die bekendstaat om zijn gewaagde shows (@MiticoMario op het sociale netwerk in de game)",
   "fr": "Mitico Mario, un danseur exotique connu pour ses spectacles outranciers (@MiticoMario sur le réseau social du jeu)"}), ("Marv Carpenter", None),
 ("Mendez", None), ("Mona Lisa", None), ("Bae-Luxe", {
   "en": "One of the two Nasty Dimez, with Roxy",
   "nl": "Een van de twee Nasty Dimez, met Roxy",
   "fr": "L'une des deux Nasty Dimez, avec Roxy"}),
 ("Roxy", {
   "en": "One of the two Nasty Dimez, with Bae-Luxe; Roxy's W-10 SMG is named after her. Players give her full name as Roxy Rashad, which is not in the game's text",
   "nl": "Een van de twee Nasty Dimez, met Bae-Luxe; Roxy's W-10 SMG is naar haar genoemd. Spelers noemen haar volledige naam Roxy Rashad, die niet in de tekst van de game staat",
   "fr": "L'une des deux Nasty Dimez, avec Bae-Luxe ; le Roxy's W-10 SMG porte son nom. Les joueurs lui donnent le nom complet de Roxy Rashad, absent du texte du jeu"}), ("Nate Bozer", {
   "en": "Named with Francisco Delgado as \"the other two\" in a Spanish line of the game's text",
   "nl": "Samen met Francisco Delgado genoemd als \"the other two\" in een Spaanse regel in de tekst van de game",
   "fr": "Cité avec Francisco Delgado comme « the other two » dans une réplique en espagnol du texte du jeu"}),
 ("Omar Dawoud", None),
 ("Pete Galecki", None), ("Petra Navarro", None), ("Phil", {
   "en": "Owner of Phil's Ammu-Nation (\"We got more guns than the law allows!\", its Snapmatic); a Phil Jr. is mentioned too",
   "nl": "Eigenaar van Phil's Ammu-Nation (\"We got more guns than the law allows!\", op Snapmatic); er wordt ook een Phil Jr. genoemd",
   "fr": "Propriétaire de Phil's Ammu-Nation (« We got more guns than the law allows! », sur Snapmatic) ; un Phil Jr. est aussi mentionné"}),
 ("Pooch", None), ("Rafa de León Navarro", {
   "en": "A boy whom Jason and Lucia rescue (\"Remember Rafa? The kid we're supposed to save?\"); players give his full name as Rafa de León Navarro",
   "nl": "Een jongen die Jason en Lucia redden (\"Remember Rafa? The kid we're supposed to save?\"); spelers noemen zijn volledige naam Rafa de León Navarro",
   "fr": "Un garçon que Jason et Lucia sauvent (« Remember Rafa? The kid we're supposed to save? ») ; les joueurs lui donnent le nom complet de Rafa de León Navarro"}),
 ("Raina Koleva", {
   "en": "In Kordell's crew (\"The black guy, that's Kordell. The woman is Raina Koleva\"); the crew says she only cares about herself",
   "nl": "In de crew van Kordell (\"The black guy, that's Kordell. The woman is Raina Koleva\"); de crew zegt dat ze alleen aan zichzelf denkt",
   "fr": "Dans l'équipe de Kordell (« The black guy, that's Kordell. The woman is Raina Koleva ») ; l'équipe dit qu'elle ne pense qu'à elle"}),
 ("Randy Kozlov", {
   "en": "Of Leonida Auto World, who has Jason and Lucia bring him the cars he wants for his showroom (\"Show them Leonida is Randy Kozlov's territory\")",
   "nl": "Van Leonida Auto World, die Jason en Lucia de auto's laat brengen die hij voor zijn showroom wil (\"Show them Leonida is Randy Kozlov's territory\")",
   "fr": "De Leonida Auto World, qui fait apporter à Jason et Lucia les voitures qu'il veut pour son showroom (« Show them Leonida is Randy Kozlov's territory »)"}),
 ("Rolo Cristóbal", {
   "en": "An old party man in a cravat (\"Señor Cristobal! Now the party can start!\"); in a Spanish line he pleads \"you can't kill Rolo Cristóbal\"",
   "nl": "Een oudere feestganger met een sjaaltje (\"Señor Cristobal! Now the party can start!\"); in een Spaanse regel smeekt hij \"you can't kill Rolo Cristóbal\"",
   "fr": "Un vieux fêtard en foulard (« Señor Cristobal! Now the party can start! ») ; dans une réplique en espagnol il supplie « you can't kill Rolo Cristóbal »"}),
 ("Rudi", {
   "en": "The shirtless man on the green pickup in the first trailer, mourned in a social post (\"RIP Rudi - C U in heaven, cuz.\"); his name is not in the game's text",
   "nl": "De man met ontbloot bovenlijf op de groene pick-up in de eerste trailer, betreurd in een social post (\"RIP Rudi - C U in heaven, cuz.\"); zijn naam staat niet in de tekst van de game",
   "fr": "L'homme torse nu sur le pick-up vert de la première bande-annonce, pleuré dans un post (« RIP Rudi - C U in heaven, cuz. ») ; son nom n'est pas dans le texte du jeu"}),
 ("Sarah Fitzroy", {
   "en": "A police officer; the game's text names her Fitzroy (\"Keep an eye on that piece of shit, Fitzroy.\"), and players give her first name as Sarah",
   "nl": "Een politieagente; de tekst van de game noemt haar Fitzroy (\"Keep an eye on that piece of shit, Fitzroy.\"), en spelers geven haar de voornaam Sarah",
   "fr": "Une policière ; le texte du jeu l'appelle Fitzroy (« Keep an eye on that piece of shit, Fitzroy. »), et les joueurs lui donnent le prénom Sarah"}),
 ("Solomon Richards", {
   "en": "The Vinewood film producer from GTA V; his name is not in GTA VI's text, and the picture is from GTA V",
   "nl": "De filmproducent uit Vinewood in GTA V; zijn naam staat niet in de tekst van GTA VI, en de afbeelding komt uit GTA V",
   "fr": "Le producteur de cinéma de Vinewood dans GTA V ; son nom n'est pas dans le texte de GTA VI, et l'image vient de GTA V"}),
 ("Spirit", {
   "en": "A crew member who takes the getaway car to draw the police away (\"Spirit's gonna take your ride and keep the pigs on his tail so we can get away\")",
   "nl": "Een crewlid dat met de vluchtauto de politie weglokt (\"Spirit's gonna take your ride and keep the pigs on his tail so we can get away\")",
   "fr": "Un membre de l'équipe qui prend la voiture pour attirer la police ailleurs (« Spirit's gonna take your ride and keep the pigs on his tail so we can get away »)"}),
 ("Tomás Caminos", {
   "en": "Lucia's son, called Tommy (\"Tomás Caminos. One year old.\"); taken into care when she went to prison and raised by her Tía Lorena. Getting him back is why Jason and Lucia steal (see the threads page)",
   "nl": "Lucia's zoon, Tommy genoemd (\"Tomás Caminos. One year old.\"); uit huis geplaatst toen ze de gevangenis in ging en opgevoed door haar Tía Lorena. Hem terugkrijgen is waarom Jason en Lucia stelen (zie de pagina over de draden)",
   "fr": "Le fils de Lucia, appelé Tommy (« Tomás Caminos. One year old. ») ; placé quand elle est allée en prison et élevé par sa Tía Lorena. Le récupérer est la raison pour laquelle Jason et Lucia volent (voir la page des fils)"}),
 ("Tootsie", {
   "en": "A pet cow with her own social account (#QueenTootsie #KawaiiCow); someone says goodbye to her (\"Guess this is goodbye, Tootsie.\")",
   "nl": "Een koe met een eigen social-media-account (#QueenTootsie #KawaiiCow); iemand neemt afscheid van haar (\"Guess this is goodbye, Tootsie.\")",
   "fr": "Une vache avec son propre compte social (#QueenTootsie #KawaiiCow) ; quelqu'un lui dit adieu (« Guess this is goodbye, Tootsie. »)"}),
 ("Tyrone Ewing", {
   "en": "A contact who buys what Jason and Lucia bring him (\"Tyrone's spot. Imperial Plaza, La Perle.\"); Tyrone's W-10 SMG is named after him. Players give his surname as Ewing, which is not in the game's text",
   "nl": "Een contact die opkoopt wat Jason en Lucia brengen (\"Tyrone's spot. Imperial Plaza, La Perle.\"); Tyrone's W-10 SMG is naar hem genoemd. Spelers noemen hem Ewing, een achternaam die niet in de tekst van de game staat",
   "fr": "Un contact qui rachète ce que Jason et Lucia lui apportent (« Tyrone's spot. Imperial Plaza, La Perle. ») ; le Tyrone's W-10 SMG porte son nom. Les joueurs lui donnent le nom de Ewing, absent du texte du jeu"}),
 ("Kevin Kueh", {
   "en": "One of the three \"tips of the Trident\", retired Navy ORCAs who made the Savage Mentality Mindset (an advert in the game's text)",
   "nl": "Een van de drie \"tips of the Trident\", gepensioneerde Navy ORCAs die de Savage Mentality Mindset bedachten (een advertentie in de tekst van de game)",
   "fr": "L'une des trois « tips of the Trident », d'anciens Navy ORCAs à l'origine du Savage Mentality Mindset (une publicité dans le texte du jeu)"}),
 ("Vinny Capsik", {
   "en": "One of the three \"tips of the Trident\", retired Navy ORCAs who made the Savage Mentality Mindset (an advert in the game's text)",
   "nl": "Een van de drie \"tips of the Trident\", gepensioneerde Navy ORCAs die de Savage Mentality Mindset bedachten (een advertentie in de tekst van de game)",
   "fr": "L'une des trois « tips of the Trident », d'anciens Navy ORCAs à l'origine du Savage Mentality Mindset (une publicité dans le texte du jeu)"}),
 ("Liz Jackson", {
   "en": "One of the three \"tips of the Trident\", retired Navy ORCAs who made the Savage Mentality Mindset (an advert in the game's text)",
   "nl": "Een van de drie \"tips of the Trident\", gepensioneerde Navy ORCAs die de Savage Mentality Mindset bedachten (een advertentie in de tekst van de game)",
   "fr": "L'une des trois « tips of the Trident », d'anciens Navy ORCAs à l'origine du Savage Mentality Mindset (une publicité dans le texte du jeu)"}),
 ("Marissa Tercio", {
   "en": "A Weazel News presenter (\"I'm Marissa Tercio, and this is Weazel News.\")",
   "nl": "Presentatrice van Weazel News (\"I'm Marissa Tercio, and this is Weazel News.\")",
   "fr": "Présentatrice de Weazel News (« I'm Marissa Tercio, and this is Weazel News. »)"}),
 ("Jerry Turner", {
   "en": "A Weazel News presenter (\"This is Jerry Turner for Weazel News.\")",
   "nl": "Presentator van Weazel News (\"This is Jerry Turner for Weazel News.\")",
   "fr": "Présentateur de Weazel News (« This is Jerry Turner for Weazel News. »)"}),
 ("Danica Howard", {
   "en": "The Statewide prosecutor (\"I wanna speak to Statewide prosecutor Danica Howard!\")",
   "nl": "De Statewide-aanklager (\"I wanna speak to Statewide prosecutor Danica Howard!\")",
   "fr": "La procureure de l'État (« I wanna speak to Statewide prosecutor Danica Howard! »)"}),
 ("Monterossa", {
   "en": "A \"Major Cartel Money guy\" whom Jason and Lucia go to meet; he deals with the Guardia Brothers",
   "nl": "Een \"Major Cartel Money guy\" die Jason en Lucia gaan ontmoeten; hij doet zaken met de Guardia Brothers",
   "fr": "Un « Major Cartel Money guy » que Jason et Lucia vont rencontrer ; il traite avec les Guardia Brothers"}),
 ("Parole Officer Walsh", {
   "en": "A parole officer in the credits as players list them; the game's text greets a \"Mr. Walsh\"",
   "nl": "Een reclasseringsambtenaar in de aftiteling zoals spelers die opsommen; de tekst van de game begroet een \"Mr. Walsh\"",
   "fr": "Un agent de probation au générique d'après la liste des joueurs ; le texte du jeu salue un « Mr. Walsh »"}),
 ("Felix the Ten", {
   "en": "Cecilia Richardson's bodyguard in Cellerica (\"I am Felix, Cecilia's personal Ten.\")",
   "nl": "De lijfwacht van Cecilia Richardson bij Cellerica (\"I am Felix, Cecilia's personal Ten.\")",
   "fr": "Le garde du corps de Cecilia Richardson chez Cellerica (« I am Felix, Cecilia's personal Ten. »)"}),
 ("Maleek Rivers", {
   "en": "The Manatees' star player and an Eris ambassador, in the news for bringing a tiger to his birthday party",
   "nl": "De sterspeler van de Manatees en ambassadeur van Eris, in het nieuws omdat hij een tijger meenam naar zijn verjaardagsfeest",
   "fr": "Le joueur vedette des Manatees et ambassadeur d'Eris, dans l'actualité pour avoir amené un tigre à sa fête d'anniversaire"}),
 ("Joe Laurino", {
   "en": "A man known from his commercials (\"The Joe Laurino. You never seen the commercials?\")",
   "nl": "Een man die bekend is van zijn reclames (\"The Joe Laurino. You never seen the commercials?\")",
   "fr": "Un homme connu pour ses publicités (« The Joe Laurino. You never seen the commercials? »)"}),
 ("MonaLi$a", {
   "en": "A star dancer at the Jack of Hearts (\"MonaLi$a to the main stage\"), with bronze, silver and gold collectible cards",
   "nl": "Een sterdanseres in de Jack of Hearts (\"MonaLi$a to the main stage\"), met bronzen, zilveren en gouden verzamelkaarten",
   "fr": "Une danseuse vedette du Jack of Hearts (« MonaLi$a to the main stage »), avec des cartes à collectionner bronze, argent et or"}),
 ("Leif Åland", {
   "en": "A world-famous tennis superstar whose live interview gets interrupted",
   "nl": "Een wereldberoemde tennisster wiens live-interview wordt onderbroken",
   "fr": "Une superstar mondiale du tennis dont l'interview en direct est interrompue"}),
 ("Manny Muscles", {
   "en": "A beach livestreamer who plays the hero (\"Nothing keeps Manny Muscles from being the hero!\")",
   "nl": "Een strandlivestreamer die de held speelt (\"Nothing keeps Manny Muscles from being the hero!\")",
   "fr": "Un streamer de plage qui joue les héros (« Nothing keeps Manny Muscles from being the hero! »)"}),
 ("Big Mike", {
   "en": "Opens a new club on the river, Big Mike's on Westbrook Drive in Salton",
   "nl": "Opent een nieuwe club aan de rivier, Big Mike's aan Westbrook Drive in Salton",
   "fr": "Ouvre un nouveau club au bord de la rivière, Big Mike's sur Westbrook Drive à Salton"}),
 ("Andre Ye", {
   "en": "A party host (\"If you haven't been to a Andre Ye Party who even are you?\")",
   "nl": "Een feestganger met eigen feesten (\"If you haven't been to a Andre Ye Party who even are you?\")",
   "fr": "Un organisateur de fêtes (« If you haven't been to a Andre Ye Party who even are you? »)"}),
 ("Little Sam", {
   "en": "A quiet man (\"That's Little Sam, he don't say much.\")",
   "nl": "Een stille man (\"That's Little Sam, he don't say much.\")",
   "fr": "Un homme discret (« That's Little Sam, he don't say much. »)"}),
 ("Stevie J", {
   "en": "A DJ who plays the VYB reopening with the Real Dimez",
   "nl": "Een dj die met de Real Dimez optreedt bij de heropening van VYB",
   "fr": "Un DJ qui joue à la réouverture du VYB avec les Real Dimez"}),
 ("Tip Dollaz", {
   "en": "A DJ at the Jack of Hearts (\"DJ Tip Dollaz gettin' this shit poppin' in Jack of Hearts\")",
   "nl": "Een dj in de Jack of Hearts (\"DJ Tip Dollaz gettin' this shit poppin' in Jack of Hearts\")",
   "fr": "Un DJ du Jack of Hearts (« DJ Tip Dollaz gettin' this shit poppin' in Jack of Hearts »)"}),
 ("Bodega the DJ", {
   "en": "A DJ (\"they call me Bodega the DJ\")",
   "nl": "Een dj (\"they call me Bodega the DJ\")",
   "fr": "Un DJ (« they call me Bodega the DJ »)"}),
 ("Bianca Celestino", {
   "en": "A weather forecaster on Spanish-language news (\"nuestra meteoróloga Bianca Celestino\")",
   "nl": "Weervrouw bij het Spaanstalige nieuws (\"nuestra meteoróloga Bianca Celestino\")",
   "fr": "Présentatrice météo des informations en espagnol (« nuestra meteoróloga Bianca Celestino »)"}),
 ("Raymond", {
   "en": "Runs the drug operation that Aldo Méndez's officers raid, as players describe it; the game's text has people looking for him",
   "nl": "Leidt de drugsoperatie die de agenten van Aldo Méndez binnenvallen, zoals spelers het beschrijven; in de tekst van de game zoeken mensen naar hem",
   "fr": "Dirige l'opération de drogue que les policiers d'Aldo Méndez démantèlent, selon les joueurs ; dans le texte du jeu, des gens le cherchent"}),
 ("Sexyy Red", {
   "en": "The rapper, appearing as herself (\"Ladies, Sexyy Red is in this biatch!\")",
   "nl": "De rapper, als zichzelf (\"Ladies, Sexyy Red is in this biatch!\")",
   "fr": "La rappeuse, dans son propre rôle (« Ladies, Sexyy Red is in this biatch! »)"}),
 ("Officer Jackson", {
   "en": "A Vice City police officer, with Officer Gutierrez under Sergeant Galecki (\"You've already met Officer Jackson, Officer Gutierrez.\")",
   "nl": "Een agent in Vice City, met agent Gutierrez onder brigadier Galecki (\"You've already met Officer Jackson, Officer Gutierrez.\")",
   "fr": "Un policier de Vice City, avec l'agent Gutierrez sous les ordres du sergent Galecki (« You've already met Officer Jackson, Officer Gutierrez. »)"}),
 ("Officer Gutierrez", {
   "en": "A Vice City police officer, with Officer Jackson under Sergeant Galecki",
   "nl": "Een agent in Vice City, met agent Jackson onder brigadier Galecki",
   "fr": "Un policier de Vice City, avec l'agent Jackson sous les ordres du sergent Galecki"}),
 ("Officer Miguel Castro", {
   "en": "A police officer (\"Officer Castro.\")",
   "nl": "Een politieagent (\"Officer Castro.\")",
   "fr": "Un policier (« Officer Castro. »)"}),
 ("Cullen", {
   "en": "An animal-rights activist sent ahead to scout a marine park, where the activists want to free orcas and manatees",
   "nl": "Een dierenactivist die vooruit wordt gestuurd naar een zeepark, waar de activisten orka's en zeekoeien willen bevrijden",
   "fr": "Un militant de la cause animale envoyé en éclaireur dans un parc marin, où les militants veulent libérer orques et lamantins"}),
 ("Dodo Jeremy", {
   "en": "One of the Dodos Rising eco activists; he brings the others in by boat to document conditions",
   "nl": "Een van de milieuactivisten van Dodos Rising; hij brengt de anderen per boot binnen om de omstandigheden vast te leggen",
   "fr": "L'un des militants écologistes de Dodos Rising ; il amène les autres en bateau pour documenter les conditions"}),
 ("Dodo Steve", {
   "en": "One of the Dodos Rising eco activists (\"Release it, Dodo Steve.\")",
   "nl": "Een van de milieuactivisten van Dodos Rising (\"Release it, Dodo Steve.\")",
   "fr": "L'un des militants écologistes de Dodos Rising (« Release it, Dodo Steve. »)"}),
 ("Bailey the Pillar", {
   "en": "A Pillar, a senior rank in Cellerica (\"Then it's Pillars, like Bailey, and Whispers, like me!\")",
   "nl": "Een Pillar, een hogere rang bij Cellerica (\"Then it's Pillars, like Bailey, and Whispers, like me!\")",
   "fr": "Une Pillar, un rang supérieur chez Cellerica (« Then it's Pillars, like Bailey, and Whispers, like me! »)"}),
 ("Judd Beaven", {
   "en": "Of CC Entertainment PLC; his partner blames everything on him (\"This was all Judd!\")",
   "nl": "Van CC Entertainment PLC; zijn partner schuift alles op hem af (\"This was all Judd!\")",
   "fr": "De CC Entertainment PLC ; son associé lui met tout sur le dos (« This was all Judd! »)"}),
 ("Wax", {
   "en": "A music producer (\"Everybody know Wax in the lab, Wax in the stu'\")",
   "nl": "Een muziekproducer (\"Everybody know Wax in the lab, Wax in the stu'\")",
   "fr": "Un producteur de musique (« Everybody know Wax in the lab, Wax in the stu' »)"}),
 ("EJ", {
   "en": "A rival in a bike race (\"Should be able to at least beat EJ.\")",
   "nl": "Een tegenstander in een fietsrace (\"Should be able to at least beat EJ.\")",
   "fr": "Un rival dans une course à vélo (« Should be able to at least beat EJ. »)"}),
 ("Brittney", {
   "en": "A new member of Billy's biker crew (\"This is Brittney, she's new, but we love her anyway.\")",
   "nl": "Een nieuw lid van de motorbende van Billy (\"This is Brittney, she's new, but we love her anyway.\")",
   "fr": "Une nouvelle membre de la bande de motards de Billy (« This is Brittney, she's new, but we love her anyway. »)"}),
 ("Arlo", {
   "en": "Kordell's contact who finds people for a job (\"He'll find the ones that will.\"); met Kordell in prison",
   "nl": "Het contact van Kordell dat mensen voor een klus zoekt (\"He'll find the ones that will.\"); leerde Kordell kennen in de gevangenis",
   "fr": "Le contact de Kordell qui trouve des gens pour un coup (« He'll find the ones that will. ») ; a connu Kordell en prison"}),
 ("Pineapples", {
   "en": "A man whose word decides whether Jason gets the boats (\"they'll hand the boats to Jason if Pineapples tells them to\")",
   "nl": "Een man wiens woord beslist of Jason de boten krijgt (\"they'll hand the boats to Jason if Pineapples tells them to\")",
   "fr": "Un homme dont la parole décide si Jason obtient les bateaux (« they'll hand the boats to Jason if Pineapples tells them to »)"}),
 ("Jacki", {
   "en": "Minds the door and keeps a dog (\"Yo, Jacki, I told you watch the motherfuckin' door!\")",
   "nl": "Bewaakt de deur en heeft een hond (\"Yo, Jacki, I told you watch the motherfuckin' door!\")",
   "fr": "Surveille la porte et a un chien (« Yo, Jacki, I told you watch the motherfuckin' door! »)"}),
 ("Ernesto", {
   "en": "Ernesto Guardia, an old gangster who once ran the town (\"If Ernesto still ran this town...\"), named in a true-crime podcast with Juan Cortez",
   "nl": "Ernesto Guardia, een oude gangster die ooit de stad runde (\"If Ernesto still ran this town...\"), genoemd in een true-crimepodcast met Juan Cortez",
   "fr": "Ernesto Guardia, un vieux gangster qui tenait autrefois la ville (« If Ernesto still ran this town... »), cité dans un podcast true crime avec Juan Cortez"}),
 ("Terro", {
   "en": "A member of the M7 gang who is called a traitor (\"Are you also a traitor, Terro?\")",
   "nl": "Een lid van de M7-bende dat een verrader wordt genoemd (\"Are you also a traitor, Terro?\")",
   "fr": "Un membre du gang M7 traité de traître (« Are you also a traitor, Terro? »)"}),
 ("Janice", {
   "en": "A woman Jason or Lucia deals with at a crate delivery and an authentication",
   "nl": "Een vrouw met wie Jason of Lucia te maken krijgt bij een levering van kratten en een echtheidscontrole",
   "fr": "Une femme que Jason ou Lucia rencontre lors d'une livraison de caisses et d'une authentification"}),
 ("Alicia", {
   "en": "A woman who gets hit in an attack (\"Oh fuck, Alicia got tagged\")",
   "nl": "Een vrouw die geraakt wordt bij een aanval (\"Oh fuck, Alicia got tagged\")",
   "fr": "Une femme touchée lors d'une attaque (« Oh fuck, Alicia got tagged »)"}),
 ("Bert", {
   "en": "A neighbour who fights the holiday rental next door (\"Living next to you is psychological warfare, Bert.\")",
   "nl": "Een buurman die strijdt tegen het vakantiehuis naast hem (\"Living next to you is psychological warfare, Bert.\")",
   "fr": "Un voisin en guerre contre la location saisonnière d'à côté (« Living next to you is psychological warfare, Bert. »)"}),
 ("Rodney", {
   "en": "An adult-film actor (\"RODNEY'S BIG DAY\"), on set with Sasha and Samantha",
   "nl": "Een pornoacteur (\"RODNEY'S BIG DAY\"), op de set met Sasha en Samantha",
   "fr": "Un acteur de films pour adultes (« RODNEY'S BIG DAY »), sur le plateau avec Sasha et Samantha"}),
 ("Sasha", {
   "en": "An actress on an adult-film set, with Rodney and the \"pool boy\"",
   "nl": "Een actrice op een pornoset, met Rodney en de \"pool boy\"",
   "fr": "Une actrice sur un tournage pour adultes, avec Rodney et le « pool boy »"}),
 ("Samantha", {
   "en": "An actress on an adult-film set, with Rodney and the \"pool boy\"",
   "nl": "Een actrice op een pornoset, met Rodney en de \"pool boy\"",
   "fr": "Une actrice sur un tournage pour adultes, avec Rodney et le « pool boy »"}),
 ("BootyBang Director", {
   "en": "Directs the adult-film shoot; players tie it to Gil Reynolds's porn business",
   "nl": "Regisseert de pornoshoot; spelers verbinden dat met het pornobedrijf van Gil Reynolds",
   "fr": "Dirige le tournage pour adultes ; les joueurs le relient au business porno de Gil Reynolds"}),
 ("Shirley Baker", {
   "en": "Miss Shirley, who gives Jason jobs in Key Lento (\"what crimes have you committed for Miss Shirley today?\")",
   "nl": "Miss Shirley, die Jason klusjes geeft in Key Lento (\"what crimes have you committed for Miss Shirley today?\")",
   "fr": "Miss Shirley, qui confie des boulots à Jason à Key Lento (« what crimes have you committed for Miss Shirley today? »)"}),
 ("Celine", {
   "en": "Miss Celine, in a guided meditation and an argument with a millionaire DJ",
   "nl": "Miss Celine, in een begeleide meditatie en een ruzie met een miljonair-dj",
   "fr": "Miss Celine, dans une méditation guidée et une dispute avec un DJ millionnaire"}),
 ("Hugo el Capitan", {
   "en": "Hugo from the Bantam Boxing gym, a fighter (Spanish commentary)",
   "nl": "Hugo van de Bantam Boxing-gym, een vechter (Spaans commentaar)",
   "fr": "Hugo de la salle Bantam Boxing, un combattant (commentaire en espagnol)"}),
 ("Debora", {
   "en": "A woman who saw something one night (\"He had a dark aura, Debora, a dark aura.\")",
   "nl": "Een vrouw die op een nacht iets zag (\"He had a dark aura, Debora, a dark aura.\")",
   "fr": "Une femme témoin d'une certaine nuit (« He had a dark aura, Debora, a dark aura. »)"}),
 ("Pablo", {
   "en": "Swimwear Pablo, a bartender moved inside from the beach bar",
   "nl": "Swimwear Pablo, een barman die van de strandbar naar binnen is verplaatst",
   "fr": "Swimwear Pablo, un barman déplacé du bar de plage vers l'intérieur"}),
 ("Bones", {
   "en": "A crew member (\"Bones, you're with me. Let's roll out.\")",
   "nl": "Een crewlid (\"Bones, you're with me. Let's roll out.\")",
   "fr": "Un membre de l'équipe (« Bones, you're with me. Let's roll out. »)"}),
 ("Dorean", {
   "en": "Works at the Rusty Anchor bar (\"it's Dorean down at the Rusty Anchor\")",
   "nl": "Werkt in bar de Rusty Anchor (\"it's Dorean down at the Rusty Anchor\")",
   "fr": "Travaille au bar le Rusty Anchor (« it's Dorean down at the Rusty Anchor »)"}),
 ("Sam the Bookie", {
   "en": "A bookie (\"Got my boy Sam the fuckin' bookie turnin' up\")",
   "nl": "Een bookmaker (\"Got my boy Sam the fuckin' bookie turnin' up\")",
   "fr": "Un bookmaker (« Got my boy Sam the fuckin' bookie turnin' up »)"}),
 ("Lexy Campbell", {
   "en": "A dancer at the Jack of Hearts (\"Hit up JOH last night. That bitch Lexy?\")",
   "nl": "Een danseres in de Jack of Hearts (\"Hit up JOH last night. That bitch Lexy?\")",
   "fr": "Une danseuse du Jack of Hearts (« Hit up JOH last night. That bitch Lexy? »)"}),
 ("Danny the Night Manager", {
   "en": "A night manager who had to give the police a statement about \"what he saw in that room\" (many chainsaws)",
   "nl": "Een nachtmanager die bij de politie een verklaring moest afleggen over \"what he saw in that room\" (veel kettingzagen)",
   "fr": "Un gérant de nuit qui a dû témoigner à la police sur « what he saw in that room » (beaucoup de tronçonneuses)"}),
 ("Marv", {
   "en": "A man who hangs out in front of the building where Jason and Lucia move in (\"Everybody calls me Marv.\")",
   "nl": "Een man die rondhangt voor het gebouw waar Jason en Lucia gaan wonen (\"Everybody calls me Marv.\")",
   "fr": "Un homme qui traîne devant l'immeuble où emménagent Jason et Lucia (« Everybody calls me Marv. »)"}),
 ("Ian", {
   "en": "A crew member who waits with the truck (\"Ian's waiting with the truck under the freeway in the decor district!\")",
   "nl": "Een crewlid dat met de truck wacht (\"Ian's waiting with the truck under the freeway in the decor district!\")",
   "fr": "Un membre de l'équipe qui attend avec le camion (« Ian's waiting with the truck under the freeway in the decor district! »)"}),
 ("Maryam Ansari", {
   "en": "A woman whose house Jason or Lucia visits (\"Go to Maryam's house\")",
   "nl": "Een vrouw wier huis Jason of Lucia bezoekt (\"Go to Maryam's house\")",
   "fr": "Une femme chez qui Jason ou Lucia se rend (« Go to Maryam's house »)"}),
 ("Sir Todd Bancroft", {
   "en": "A treasure hunter whose death is announced (\"the great Sir Todd Bancroft. RIP to the greatest treasure hunter\")",
   "nl": "Een schattenjager wiens dood wordt aangekondigd (\"the great Sir Todd Bancroft. RIP to the greatest treasure hunter\")",
   "fr": "Un chasseur de trésors dont la mort est annoncée (« the great Sir Todd Bancroft. RIP to the greatest treasure hunter »)"}),
 ("Frankie Delight", {
   "en": "Runs the Delights club, where Linda Sykes works",
   "nl": "Runt club Delights, waar Linda Sykes werkt",
   "fr": "Dirige le club Delights, où travaille Linda Sykes"}),
 ("Jack Duval", {
   "en": "Jason's father, called Jackie, whom Jason visited on family days at Carcer Correctional (see the pop-culture page)",
   "nl": "De vader van Jason, Jackie genoemd, die Jason op familiedagen bezocht in Carcer Correctional (zie de popcultuurpagina)",
   "fr": "Le père de Jason, appelé Jackie, à qui Jason rendait visite les jours de visite à Carcer Correctional (voir la page pop culture)"}),
 ("Zaria \"Ri Ri\" Luckett", {
   "en": "Ri Ri, whom someone calls for (\"Where's Ri Ri?\")",
   "nl": "Ri Ri, naar wie iemand roept (\"Where's Ri Ri?\")",
   "fr": "Ri Ri, que quelqu'un appelle (« Where's Ri Ri? »)"}),
 ("Nayib", {
   "en": "A man greeted on the street (\"Yo, Nayib!\")",
   "nl": "Een man die op straat wordt begroet (\"Yo, Nayib!\")",
   "fr": "Un homme salué dans la rue (« Yo, Nayib! »)"}),
 ("Marcel", {
   "en": "A rapper (\"it's Marcel, boy, look, real money\")",
   "nl": "Een rapper (\"it's Marcel, boy, look, real money\")",
   "fr": "Un rappeur (« it's Marcel, boy, look, real money »)"}),
 ("Roscoe", {
   "en": "A man greeted on the street (\"Yo. What up, Roscoe?\")",
   "nl": "Een man die op straat wordt begroet (\"Yo. What up, Roscoe?\")",
   "fr": "Un homme salué dans la rue (« Yo. What up, Roscoe? »)"}),
 ("Andrew from Chuck's", {
   "en": "Answers the phone at Chuck's Tackle & Shot (\"Chuck's, this is Andrew.\")",
   "nl": "Neemt de telefoon op bij Chuck's Tackle & Shot (\"Chuck's, this is Andrew.\")",
   "fr": "Répond au téléphone chez Chuck's Tackle & Shot (« Chuck's, this is Andrew. »)"}),
 ("Isabella Brady", {
   "en": "Mentioned in passing (\"say hello to Isabella for me\")",
   "nl": "Terloops genoemd (\"say hello to Isabella for me\")",
   "fr": "Mentionnée en passant (« say hello to Isabella for me »)"}),
 ("Abel", {
   "en": "Dirty Abel, a name in the game's text",
   "nl": "Dirty Abel, een naam in de tekst van de game",
   "fr": "Dirty Abel, un nom dans le texte du jeu"}),
 ("Kent Andrews", {
   "en": "Named in the game's credits as players list them; nothing more about them in the game's text yet",
   "nl": "Genoemd in de aftiteling van de game zoals spelers die opsommen; verder nog niets over hen in de tekst van de game",
   "fr": "Cité au générique du jeu d'après la liste des joueurs ; rien de plus à son sujet dans le texte du jeu pour l'instant"}),
 ("Peewees Squatter", {
   "en": "Named in the game's credits as players list them; nothing more about them in the game's text yet",
   "nl": "Genoemd in de aftiteling van de game zoals spelers die opsommen; verder nog niets over hen in de tekst van de game",
   "fr": "Cité au générique du jeu d'après la liste des joueurs ; rien de plus à son sujet dans le texte du jeu pour l'instant"}),
 ("Percy", {
   "en": "Named in the game's credits as players list them; nothing more about them in the game's text yet",
   "nl": "Genoemd in de aftiteling van de game zoals spelers die opsommen; verder nog niets over hen in de tekst van de game",
   "fr": "Cité au générique du jeu d'après la liste des joueurs ; rien de plus à son sujet dans le texte du jeu pour l'instant"}),
 ("Drunk Aussie", {
   "en": "Named in the game's credits as players list them; nothing more about them in the game's text yet",
   "nl": "Genoemd in de aftiteling van de game zoals spelers die opsommen; verder nog niets over hen in de tekst van de game",
   "fr": "Cité au générique du jeu d'après la liste des joueurs ; rien de plus à son sujet dans le texte du jeu pour l'instant"}),
 ("Priscilla Pace", {
   "en": "Named in the game's credits as players list them; nothing more about them in the game's text yet",
   "nl": "Genoemd in de aftiteling van de game zoals spelers die opsommen; verder nog niets over hen in de tekst van de game",
   "fr": "Cité au générique du jeu d'après la liste des joueurs ; rien de plus à son sujet dans le texte du jeu pour l'instant"}),
 ("The Pianist", {
   "en": "Played by the producer Scott Storch, as players list the credits; nothing more in the game's text yet",
   "nl": "Gespeeld door producer Scott Storch, zoals spelers de aftiteling opsommen; verder nog niets in de tekst van de game",
   "fr": "Joué par le producteur Scott Storch, d'après la liste des joueurs ; rien de plus dans le texte du jeu pour l'instant"}),
 ("Camillo", {
   "en": "Named in the game's credits as players list them; nothing more about them in the game's text yet",
   "nl": "Genoemd in de aftiteling van de game zoals spelers die opsommen; verder nog niets over hen in de tekst van de game",
   "fr": "Cité au générique du jeu d'après la liste des joueurs ; rien de plus à son sujet dans le texte du jeu pour l'instant"}),
 ("Cygnus", {
   "en": "Named in the game's credits as players list them; nothing more about them in the game's text yet",
   "nl": "Genoemd in de aftiteling van de game zoals spelers die opsommen; verder nog niets over hen in de tekst van de game",
   "fr": "Cité au générique du jeu d'après la liste des joueurs ; rien de plus à son sujet dans le texte du jeu pour l'instant"}),
 ("TV Man", {
   "en": "Named in the game's credits as players list them; nothing more about them in the game's text yet",
   "nl": "Genoemd in de aftiteling van de game zoals spelers die opsommen; verder nog niets over hen in de tekst van de game",
   "fr": "Cité au générique du jeu d'après la liste des joueurs ; rien de plus à son sujet dans le texte du jeu pour l'instant"}),
 ("Alex Consani", {
   "en": "The model, in a voice-only role as players list it; her name is not in the game's text",
   "nl": "Het model, in een stemrol zoals spelers die opsommen; haar naam staat niet in de tekst van de game",
   "fr": "Le mannequin, dans un rôle vocal d'après la liste des joueurs ; son nom n'est pas dans le texte du jeu"}),
 ("Rob the car salesman", None), ("Rocky Chavez", None),
 ("Rosella Gallo", {
   "en": "Shares the Gallo name with Giorgio", "nl": "Deelt de naam Gallo met Giorgio", "fr": "Porte le nom Gallo, comme Giorgio"}),
 ("Sandy", None), ("Shanese", None), ("Sparky", None), ("Stefanie Gates", {
   "en": "Counselor Gates, a new counselor (\"Stefanie Gates. Transferred over from county.\"); she greets her client with \"I'm Stefanie. Do you know why you're here?\"",
   "nl": "Counselor Gates, een nieuwe begeleidster (\"Stefanie Gates. Transferred over from county.\"); ze begroet haar cliënt met \"I'm Stefanie. Do you know why you're here?\"",
   "fr": "Counselor Gates, une nouvelle conseillère (« Stefanie Gates. Transferred over from county. ») ; elle accueille sa cliente par « I'm Stefanie. Do you know why you're here? »"}), ("Tyrone Russo", {
   "en": "Shares the Russo name with the president", "nl": "Deelt de naam Russo met de president", "fr": "Porte le nom Russo, comme le président"}),
 ("Valentina", None), ("Vicki", None), ("Viper", None), ("Wyman", None), ("Yago Jimenez", {
   "en": "A car man whom Jason and Lucia help with modifications (\"Car's looking good, Yago.\"); the game's text calls him Yago",
   "nl": "Een automan die Jason en Lucia helpen met aanpassingen (\"Car's looking good, Yago.\"); de tekst van de game noemt hem Yago",
   "fr": "Un passionné d'autos que Jason et Lucia aident à modifier sa voiture (« Car's looking good, Yago. ») ; le texte du jeu l'appelle Yago"}), ("Yasmani Cabrera", {
   "en": "Shop owner with CCTV screens in his office; players tie him to the circle (LEAD)", "nl": "Winkeleigenaar met camerabeelden in zijn kantoor; spelers koppelen hem aan de kring (LEAD)", "fr": "Commerçant aux écrans de vidéosurveillance dans son bureau ; des joueurs le relient au cercle (LEAD)"}),
 ("Yvonne", {
   "en": "Leader of the Dodos Rising eco activists, whom players call Mother Dodo; the Dodos send Jason or Lucia to her (\"Yvonne is really counting on us, Chosen-Baby-Dodo-Lucia\")",
   "nl": "Leider van de milieuactivisten van Dodos Rising, door spelers Mother Dodo genoemd; de Dodos sturen Jason of Lucia naar haar toe (\"Yvonne is really counting on us, Chosen-Baby-Dodo-Lucia\")",
   "fr": "Cheffe des militants écologistes de Dodos Rising, que les joueurs appellent Mother Dodo ; les Dodos envoient Jason ou Lucia vers elle (« Yvonne is really counting on us, Chosen-Baby-Dodo-Lucia »)"}),
 ("Yolanda", None), ("Zach", None), ("Zeek", None),
 ("The Cellerica girls (Cassie, Jenna, Lauren, Megan, Natalie)", {
   "en": "Five characters named after Cellerica in the files", "nl": "Vijf personages die in de bestanden naar Cellerica zijn genoemd", "fr": "Cinq personnages nommés d'après Cellerica dans les fichiers"}),
 ("The Tallaloko party guests (BU, DJ BD, DJ SJ, KB, SK, SR)", {
   "en": "Known only by initials; DJ BD may be the DJ B Jamz players found at a Tallaloko house", "nl": "Alleen bekend bij initialen; DJ BD is mogelijk de DJ B Jamz die spelers vonden bij een huis in Tallaloko", "fr": "Connus seulement par leurs initiales ; DJ BD est peut-être le DJ B Jamz que des joueurs ont trouvé dans une maison de Tallaloko"}),
 ("DJ SJ's manager", None), ("Donatello Lambrini's assistant", None), ("Niko Bellic", {
   "en": "From GTA IV: an older, grey-haired Niko turns up late in the story, while Jason and Lucia work with Giorgio Gallo; the game greets him as \"Niko Bellic, my brother\" (in the credits: The Hitman)",
   "nl": "Uit GTA IV: een oudere, grijze Niko duikt laat in het verhaal op, terwijl Jason en Lucia met Giorgio Gallo werken; de game begroet hem als \"Niko Bellic, my brother\" (in de aftiteling: The Hitman)",
   "fr": "Venu de GTA IV : un Niko plus âgé, aux cheveux gris, apparaît tard dans l'histoire, quand Jason et Lucia travaillent avec Giorgio Gallo ; le jeu le salue d'un « Niko Bellic, my brother » (au générique : The Hitman)"}), ("The hotel widow", None),
 ("The statewide attorney", None), ("The Mr. Mangrove hunter", None), ("Pisswasser Nein", None), ("Vypertec", None),
]

# Better descriptions for characters the library list already has (overrides its "What" column)
LIB_WHAT = {
 "noah": {"en": "One of the Dodos Rising eco activists (\"Dodo Noah has fallen\", the game's text)",
          "nl": "Een van de milieuactivisten van Dodos Rising (\"Dodo Noah has fallen\", tekst van de game)",
          "fr": "L'un des militants écologistes de Dodos Rising (« Dodo Noah has fallen », texte du jeu)"},
 "tyler": {"en": "One of the Dodos Rising eco activists (players call him Dodo Tyler); Lucia meets him (\"You must be Tyler\")",
           "nl": "Een van de milieuactivisten van Dodos Rising (spelers noemen hem Dodo Tyler); Lucia ontmoet hem (\"You must be Tyler\")",
           "fr": "L'un des militants écologistes de Dodos Rising (les joueurs l'appellent Dodo Tyler) ; Lucia le rencontre (« You must be Tyler »)"},
 "dwnply": {"en": "His real name is Gilbert (\"yo real name GILBERT\", the game's text)",
            "nl": "Zijn echte naam is Gilbert (\"yo real name GILBERT\", tekst van de game)",
            "fr": "Son vrai nom est Gilbert (« yo real name GILBERT », texte du jeu)"},
 "kat": {"en": "Katerina Rosselli, Mattia's girlfriend, who was in prison with Lucia (\"Name's... Kat. Katerina Rosseli\")",
         "nl": "Katerina Rosselli, de vriendin van Mattia, die met Lucia in de gevangenis zat (\"Name's... Kat. Katerina Rosseli\")",
         "fr": "Katerina Rosselli, la petite amie de Mattia, qui était en prison avec Lucia (« Name's... Kat. Katerina Rosseli »)"},
 "linda": {"en": "Linda Sykes (\"Sykes. Linda Sykes. S-Y-K-E-S\", the game's text)",
           "nl": "Linda Sykes (\"Sykes. Linda Sykes. S-Y-K-E-S\", tekst van de game)",
           "fr": "Linda Sykes (« Sykes. Linda Sykes. S-Y-K-E-S », texte du jeu)"},
 "mr. mangrove": {"en": "The Skunk Ape, Leonida's swamp cryptid; see [The Skunk Ape (Mr. Mangrove)](../../mysteries/skunk-ape.md)",
                  "nl": "De Skunk Ape, het moerasmonster van Leonida; zie [The Skunk Ape (Mr. Mangrove)](../../mysteries/skunk-ape.md)",
                  "fr": "Le Skunk Ape, le cryptide des marais de Leonida ; voir [The Skunk Ape (Mr. Mangrove)](../../mysteries/skunk-ape.md)"},
 "moses": {"en": "Moses \"Mo\" Watkins, who buys stolen vehicles (\"take it to Moses Watkins\", the game's text)",
           "nl": "Moses \"Mo\" Watkins, die gestolen voertuigen opkoopt (\"take it to Moses Watkins\", tekst van de game)",
           "fr": "Moses « Mo » Watkins, qui rachète les véhicules volés (« take it to Moses Watkins », texte du jeu)"},
 "nicole": {"en": "Nicole Park (\"Nicole Park, right?\", the game's text)",
            "nl": "Nicole Park (\"Nicole Park, right?\", tekst van de game)",
            "fr": "Nicole Park (« Nicole Park, right? », texte du jeu)"},
 "papa audacity": {"en": "A masked man in a racing suit who hands out jobs; the police do not know who he is, and the \"grindset bros\" follow him (the game's text)",
                   "nl": "Een gemaskerde man in racepak die klussen uitdeelt; de politie weet niet wie hij is, en de \"grindset bros\" volgen hem (tekst van de game)",
                   "fr": "Un homme masqué en combinaison de course qui confie des missions ; la police ignore qui il est, et les « grindset bros » le suivent (texte du jeu)"},
 "wyman": {
   "en": "Runs Wyman's World Auto Salvage and the Thrillbilly Mud Club; Jason and Lucia meet him working on his car (\"Met a guy out there, workin' on his car. Wyman.\")",
   "nl": "Runt Wyman's World Auto Salvage en de Thrillbilly Mud Club; Jason en Lucia ontmoeten hem terwijl hij aan zijn auto sleutelt (\"Met a guy out there, workin' on his car. Wyman.\")",
   "fr": "Tient Wyman's World Auto Salvage et le Thrillbilly Mud Club ; Jason et Lucia le rencontrent en train de bricoler sa voiture (« Met a guy out there, workin' on his car. Wyman. »)"},
 "don antonio de ramos": {"en": "The lord of the lands in the in-game telenovela Destiny Spread Your Wings (\"I am Don Antonio de Ramos, lord of these lands\"), father of José Luis de Ramos",
                          "nl": "De landheer in de telenovela Destiny Spread Your Wings in de game (\"I am Don Antonio de Ramos, lord of these lands\"), vader van José Luis de Ramos",
                          "fr": "Le seigneur des terres dans la telenovela du jeu Destiny Spread Your Wings (« I am Don Antonio de Ramos, lord of these lands »), père de José Luis de Ramos"},
 "dobbs": {"en": "A diver whom Jason has to rescue when he is hurt underwater (\"Dobbs is bleeding, look!\", \"Rescue Dobbs\")",
           "nl": "Een duiker die Jason moet redden als hij onder water gewond raakt (\"Dobbs is bleeding, look!\", \"Rescue Dobbs\")",
           "fr": "Un plongeur que Jason doit sauver quand il est blessé sous l'eau (« Dobbs is bleeding, look! », « Rescue Dobbs »)"},
 "domestobot": {"en": "A broken household robot that talks when you speak to it (\"I am Domestobot. Domestobot lives to serve.\"); its arms and wheels no longer work",
                "nl": "Een kapotte huishoudrobot die praat als je hem aanspreekt (\"I am Domestobot. Domestobot lives to serve.\"); zijn armen en wielen werken niet meer",
                "fr": "Un robot ménager en panne qui parle quand on s'adresse à lui (« I am Domestobot. Domestobot lives to serve. ») ; ses bras et ses roues ne fonctionnent plus"},
 "delord nathan alford": {"en": "A defensive end, number 50, for the Manatees on a collectible football card",
                          "nl": "Een defensive end, nummer 50, van de Manatees op een verzamelbare footballkaart",
                          "fr": "Un defensive end, numéro 50, des Manatees sur une carte de football à collectionner"},
 "dartanyon pearson": {"en": "Wide receiver, number 84, for the Liberty City Wrath on a collectible card; a social post mentions buying his jersey",
                       "nl": "Wide receiver, nummer 84, van de Liberty City Wrath op een verzamelkaart; een social post noemt het kopen van zijn shirt",
                       "fr": "Wide receiver, numéro 84, des Liberty City Wrath sur une carte à collectionner ; un post évoque l'achat de son maillot"},
 "d-man": {"en": "A man in a naval aviator's uniform whom a mission says to handle (\"Deal with D-Man\")",
           "nl": "Een man in het uniform van een marinevlieger die je in een missie moet aanpakken (\"Deal with D-Man\")",
           "fr": "Un homme en uniforme d'aviateur de la marine dont une mission dit de s'occuper (« Deal with D-Man »)"},
 "cyrus": {"en": "A dancer on a Delights Dancers collectible card (Ladies Night: The Silk Diaries)",
           "nl": "Een danser op een verzamelkaart van de Delights Dancers (Ladies Night: The Silk Diaries)",
           "fr": "Un danseur sur une carte à collectionner des Delights Dancers (Ladies Night: The Silk Diaries)"},
 "dr. placebo": {"en": "The pill-headed villain on the cover of the RX-MEN comic from ED Comics, an X-Men parody; he also has collectible versions (Pink, Blue, Orange, Light Blue)",
                 "nl": "De schurk met een pilkop op de cover van de RX-MEN-strip van ED Comics, een X-Men-parodie; er zijn ook verzamelversies van hem (Pink, Blue, Orange, Light Blue)",
                 "fr": "Le méchant à tête de gélule sur la couverture du comic RX-MEN d'ED Comics, une parodie des X-Men ; il a aussi des versions à collectionner (Pink, Blue, Orange, Light Blue)"},
 "yolanda": {"en": "An inmate who shares a prison dormitory with Lucia in the opening; Lucia can help with her crossword (clue \"Planet of love\", five letters), see Lucia's page",
             "nl": "Een gedetineerde die aan het begin van de game een slaapzaal deelt met Lucia; Lucia kan helpen met haar kruiswoordpuzzel (omschrijving \"Planet of love\", vijf letters), zie de pagina van Lucia",
             "fr": "Une détenue qui partage un dortoir de prison avec Lucia au début du jeu ; Lucia peut l'aider pour ses mots croisés (définition « Planet of love », cinq lettres), voir la page de Lucia"},
 "karim": {"en": "The man who can crack the hard drive, once Jason and Lucia help him \"get even with his old buddy Kordell\"",
           "nl": "De man die de harde schijf kan kraken, zodra Jason en Lucia hem helpen \"get even with his old buddy Kordell\"",
           "fr": "L'homme qui peut craquer le disque dur, une fois que Jason et Lucia l'aident à « get even with his old buddy Kordell »"},
 "kordell grant": {"en": "Leads a crew with Raina Koleva; once worked with Raul (\"They used to work together, Raul and Kordell\") and later turns on him; Karim wants revenge on him",
                   "nl": "Leidt een crew met Raina Koleva; werkte ooit met Raul (\"They used to work together, Raul and Kordell\") en keert zich later tegen hem; Karim wil wraak op hem",
                   "fr": "Dirige une équipe avec Raina Koleva ; a travaillé avec Raul (« They used to work together, Raul and Kordell ») et se retourne ensuite contre lui ; Karim veut se venger de lui"},
 "rosebud": {"en": "One of the Dodos Rising eco activists (players call her Dodo Rosebud)",
             "nl": "Een van de milieuactivisten van Dodos Rising (spelers noemen haar Dodo Rosebud)",
             "fr": "L'une des militantes écologistes de Dodos Rising (les joueurs l'appellent Dodo Rosebud)"},
}
lib = (BASE / "trivia/library/characters.md").read_text(encoding="utf-8").splitlines()
main_names = {n.lower() for _, n, _, _, _ in C}
skip = {"andrew node", "dr. merle", "martha & lyle", "frank", "godfrey", "max manhours bro", "alvan west",
        "bret vogel", "mattia", "camila fuentes", "giorgio gallo", "jason duval", "lucia caminos", "cal hampton", "rita", "scarlet",
        "donatello lambrini", "nancy", "andrew", "counselor gates"}
others = []
for line in lib:
    cells = [x.strip() for x in line.strip().strip("|").split("|")]
    if len(cells) < 3 or not cells[2].startswith("CONFIRMED") or cells[1] in GROUP_WORDS:
        continue
    name = re.sub(r"\s*\(\[[^]]*\]\([^)]*\)\)", "", cells[0]).strip()
    if name.lower() in main_names or name.lower() in skip:
        continue
    others.append((name, LIB_WHAT.get(name.lower(), {}).get(LANG, cells[1])))
by_name = {n.lower(): i for i, (n, _) in enumerate(others)}
for name, what in MODELS:
    first = name.split()[0].lower()
    if name.lower() in by_name:
        continue
    if first in by_name and " " in name and not name.startswith("The "):   # the library's "Kenton" is the model's Kenton Rees
        i = by_name[first]
        others[i] = (name, (what or {}).get(LANG) or others[i][1])
        continue
    others.append((name, (what or {}).get(LANG) or O["model"]))
MATCH = {"The Cellerica girls (Cassie, Jenna, Lauren, Megan, Natalie)": "Cellerica", "The Tallaloko party guests (BU, DJ BD, DJ SJ, KB, SK, SR)": "DJ B Jamz"}
others.sort(key=lambda t: re.sub(r"^(the|de|le|la|les)\s+", "", t[0].lower()))

out += [f"### {O['head']}", "", O["intro"], "", "| " + " | ".join(O["cols"]) + " |", "|---|---|---|"]
for name, what in others:
    core = MATCH.get(name) or re.sub(r"^(The|De|Le|La)\s+", "", re.sub(r"\s*\(.*\)$", "", name))
    rx = re.compile(r"\b" + re.escape(core) + r"\b") if len(core) > 3 else None
    hits = sorted(((len(rx.findall(text[p])), p) for p in files if rx and rx.search(text[p])), key=lambda t: (-t[0], str(t[1]))) if rx else []
    links = []
    for _, fp in hits[:3]:
        rel = fp.relative_to(ROOT)
        shown = BASE / rel if (BASE / rel).exists() else fp
        links.append(f"[{title_of(shown)}]({Path('../..', rel).as_posix()})")
    if len(hits) > 3:
        links.append(T["more"].format(n=len(hits) - 3))
    out.append(f"| {name} | {what} | {', '.join(links) or T['none']} |")
out.append("")
raw = OUT.read_text(encoding="utf-8").replace("\r\n", "\n").split("\n")
head = f"## {T['title']}"
keep = raw[:raw.index(head)] if head in raw else raw + [""]
while keep and keep[-1] == "":
    keep.pop()
OUT.write_text("\n".join(keep + [""] + out), encoding="utf-8")
print(OUT, sum(1 for c in C), "characters")
