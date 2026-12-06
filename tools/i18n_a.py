"""Mill in German, Dutch, French, Spanish, Italian and Catalan (machine translated)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from i18n_common import write  # noqa: E402

CP_KEYS = ["title", "game", "none", "playing", "play", "started", "reset", "was_reset", "confirm_reset", "stop",
           "settings", "pictures", "layout", "layout_auto", "layout_portrait", "layout_landscape", "pieces", "level"]


def lang(code, title, names, levels, help_, mine, yours, repeat, status, quit_, restart, say, panel, store, cp, intent, voc):
    return dict(lang=code, title=title, names=names, levels=levels, help=help_, where_mine=mine, where_yours=yours,
                repeat=repeat, status_q=status, quit=quit_, restart=restart, say=say, panel=panel, store=store,
                cp=dict(zip(CP_KEYS, cp)), intent=intent, voc=voc)


def says(*t):
    keys = ["intro", "welcome_back", "bye", "list", "none", "rules", "your_place", "your_move", "your_fly",
            "you_can_fly", "i_place", "i_move", "i_take", "you_mill", "you_took", "not_empty", "not_yours",
            "not_mine", "not_neighbour", "cannot_take_mill", "say_point", "say_from_to", "status", "yours_are",
            "mine_are", "won", "lost", "draw", "help"]
    assert len(t) == len(keys), len(t)
    return dict(zip(keys, t))


def panel(you, emkay, to_place, your_turn, take, won, lost, draw):
    return {"you": you, "emkay": emkay, "to_place": to_place, "your_turn": your_turn, "take": take,
            "won": won, "lost": lost, "draw": draw}


L = {}

L["de-DE"] = lang(
    "de", "Mühle", ["mühle", "mühlespiel", "das mühlespiel", "nine men's morris"],
    {"easy": ["leicht", "einfach", "für kinder"], "hard": ["schwer", "schwierig"]},
    ["hilfe", "wie spielt man", "was muss ich tun", "regeln"],
    ["wo sind meine steine", "meine steine", "wo bin ich"], ["wo sind deine steine", "deine steine", "wo bist du"],
    ["wiederhole", "sag das nochmal", "was hast du gemacht", "was war dein zug", "dein zug"],
    ["wie viele steine", "spielstand", "wie stehe ich", "status"],
    ["hör auf zu spielen", "spiel beenden", "ich will aufhören", "spiel pausieren", "stopp das spiel"],
    ["von vorne", "neu anfangen", "neues spiel"],
    says("Willkommen bei Mühle!", "Willkommen zurück bei Mühle.", "Das Spiel ist gespeichert. Sag spiele Mühle, um weiterzumachen.",
         "{items} und {last}", "keine",
         "Du spielst Weiß, ich spiele Schwarz, und du fängst an. Die Punkte sind von 1 bis 24 nummeriert, Reihe für Reihe, wie auf dem Bildschirm. Zuerst setzen wir unsere neun Steine, einen nach dem anderen. Dann ziehen wir sie entlang der Linien. Drei in einer Reihe sind eine Mühle, und dann nimmt man einen Stein des anderen. Spielst du auf einem echten Brett? Dann zieh meine Steine, wie ich es sage.",
         "Du hast noch {hand} Steine zu setzen. Wohin setzt du einen?", "Dein Zug: sag von wo nach wo, zum Beispiel von 7 nach 8.",
         "Du hast noch drei Steine, also darfst du springen: sag von wo zu einem beliebigen freien Punkt.",
         "Du hast noch drei Steine - jetzt darfst du auf jeden freien Punkt springen.",
         ["Ich setze auf {to}.", "Ich nehme {to}."], "Ich ziehe von {frm} nach {to}.", "Mühle! Ich nehme deinen Stein auf {take}.",
         "Eine Mühle! Welchen meiner Steine nimmst du?", "Du nimmst meinen Stein auf {p}.", "{p} ist nicht frei.",
         "Auf {p} steht kein Stein von dir.", "Auf {p} steht kein Stein von mir.",
         "{frm} und {to} liegen nicht nebeneinander - zieh entlang einer Linie zum nächsten Punkt.",
         "Mein Stein auf {p} steht in einer Mühle, den darfst du nicht nehmen. Nimm einen anderen.",
         "Sag einen Punkt von 1 bis 24.", "Sag von wo nach wo, zum Beispiel von 7 nach 8.", "Du hast {you} Steine, ich habe {me}.",
         "Deine Steine stehen auf {points}.", "Meine Steine stehen auf {points}.",
         ["Du hast gewonnen! Gut gespielt - ich kann nicht mehr ziehen.", "Du hast gewonnen! Ein echter Mühlemeister."],
         "Ich habe gewonnen! Das war ein gutes Spiel - sag neues Spiel für noch eins.",
         "Fünfzig Züge, ohne dass ein Stein genommen wurde - unentschieden.",
         "Setzen: sag einen Punkt, zum Beispiel 7. Ziehen: sag von wo nach wo, zum Beispiel von 7 nach 8. Nehmen: nach einer Mühle sagst du, welchen meiner Steine du nimmst. Du kannst auch fragen, wo meine Steine sind, wo deine sind, oder was mein Zug war."),
    panel("Du", "Emkay", "zu setzen", "Du bist dran", "Nimm einen Stein!", "Du hast gewonnen!", "Emkay hat gewonnen", "Unentschieden"),
    {"name": "Mühle", "description": "Mühle gegen Emkay per Stimme. Setze deine neun Steine, ziehe sie entlang der Linien, baue Mühlen und nimm Emkays Steine. Die Punkte sind von 1 bis 24 nummeriert - spiel auf dem Bildschirm oder auf deinem eigenen Brett, während Emkay seine Züge ansagt. Sag \"spiele Mühle\".",
     "examples": ["spiele Mühle", "7", "von 7 nach 8", "nimm 15", "wo sind deine Steine", "was war dein Zug", "spiele eine leichte Mühle", "hör auf zu spielen"]},
    ["Mühle", "Das Spiel", "Kein gespeichertes Spiel – sag spiele, um eins zu starten.", "Das Spiel läuft gerade.", "Auf dem Gerät spielen", "Es startet auf dem Gerät.", "Neu anfangen", "Das gespeicherte Spiel ist weg.", "Das gespeicherte Spiel wegwerfen?", "Spiel beenden", "Einstellungen", "Bilder zeigen", "Bildschirmausrichtung", "Wie der Bildschirm steht", "Hochformat", "Querformat", "Steine (du – Emkay)", "Stufe"],
    ["spiele mühle", "lass uns mühle spielen", "starte mühle", "starte mühle von vorne", "mühle weiterspielen", "ich will mühle spielen",
     "spiele (eine leichte|eine schwere) mühle", "spiele das mühlespiel", "mühle"],
    ["mühle", "mühlespiel"])

L["nl-NL"] = lang(
    "nl", "Molenspel", ["molenspel", "molen", "het molenspel", "nine men's morris"],
    {"easy": ["makkelijk", "makkelijke", "voor kinderen"], "hard": ["moeilijk", "moeilijke"]},
    ["help", "hoe speel je", "wat moet ik doen", "regels"],
    ["waar zijn mijn stenen", "mijn stenen", "waar ben ik"], ["waar zijn jouw stenen", "jouw stenen", "waar ben jij"],
    ["herhaal", "zeg dat nog eens", "wat deed je", "wat was je zet", "jouw zet"],
    ["hoeveel stenen", "stand", "hoe sta ik ervoor", "status"],
    ["stop met spelen", "stop het spel", "ik wil stoppen", "pauzeer het spel", "spel stoppen"],
    ["opnieuw beginnen", "van voren af aan", "nieuw spel"],
    says("Welkom bij Molenspel!", "Welkom terug bij Molenspel.", "Het spel is bewaard. Zeg speel Molenspel om verder te gaan.",
         "{items} en {last}", "geen",
         "Jij speelt wit, ik speel zwart, en jij begint. De punten zijn genummerd van 1 tot 24, rij voor rij, zoals op het scherm. Eerst zetten we onze negen stenen, één voor één. Dan schuiven we ze langs de lijnen. Drie op een rij is een molen, en dan pak je een steen van de ander. Speel je op een echt bord? Verzet dan mijn stenen zoals ik zeg.",
         "Je hebt nog {hand} stenen te zetten. Waar zet je er een?", "Jouw zet: zeg van waar naar waar, bijvoorbeeld van 7 naar 8.",
         "Je hebt nog drie stenen, dus je mag springen: zeg van waar naar een willekeurig leeg punt.",
         "Je hebt nog drie stenen - nu mag je naar elk leeg punt springen.",
         ["Ik zet op {to}.", "Ik neem {to}."], "Ik schuif van {frm} naar {to}.", "Molen! Ik pak jouw steen op {take}.",
         "Een molen! Welke steen van mij pak je?", "Je pakt mijn steen op {p}.", "{p} is niet leeg.",
         "Er staat geen steen van jou op {p}.", "Er staat geen steen van mij op {p}.",
         "{frm} en {to} liggen niet naast elkaar - schuif langs een lijn naar het volgende punt.",
         "Mijn steen op {p} staat in een molen, die mag je niet pakken. Pak een andere.",
         "Zeg een punt van 1 tot 24.", "Zeg van waar naar waar, bijvoorbeeld van 7 naar 8.", "Jij hebt {you} stenen, ik heb er {me}.",
         "Jouw stenen staan op {points}.", "Mijn stenen staan op {points}.",
         ["Je hebt gewonnen! Goed gespeeld - ik kan niet meer zetten.", "Je hebt gewonnen! Een echte molenmeester."],
         "Ik heb gewonnen! Dat was een goed spel - zeg nieuw spel voor nog een.",
         "Vijftig zetten zonder dat er een steen gepakt is - het is gelijkspel.",
         "Zetten: zeg een punt, bijvoorbeeld 7. Schuiven: zeg van waar naar waar, bijvoorbeeld van 7 naar 8. Pakken: na een molen zeg je welke steen van mij je pakt. Je kunt ook vragen waar mijn stenen staan, waar de jouwe staan, of wat mijn zet was."),
    panel("Jij", "Emkay", "te zetten", "Jouw beurt", "Pak een steen!", "Jij wint!", "Emkay wint", "Gelijkspel"),
    {"name": "Molenspel", "description": "Molenspel tegen Emkay met je stem. Zet je negen stenen, schuif ze langs de lijnen, maak molens en pak Emkays stenen. De punten zijn genummerd van 1 tot 24 - speel op het scherm, of op je eigen bord terwijl Emkay zijn zetten zegt. Zeg \"speel Molenspel\".",
     "examples": ["speel Molenspel", "7", "van 7 naar 8", "pak 15", "waar zijn jouw stenen", "wat was je zet", "speel een makkelijk Molenspel", "stop met spelen"]},
    ["Molenspel", "Het spel", "Geen bewaard spel – zeg speel om er een te beginnen.", "Het spel is nu bezig.", "Speel op het apparaat", "Het begint op het apparaat.", "Opnieuw beginnen", "Het bewaarde spel is weg.", "Het bewaarde spel weggooien?", "Stop het spel", "Instellingen", "Afbeeldingen tonen", "Schermstand", "Zoals het scherm staat", "Staand", "Liggend", "Stenen (jij – Emkay)", "Niveau"],
    ["speel molenspel", "laten we molenspel spelen", "start molenspel", "start molenspel opnieuw", "ga verder met molenspel",
     "ik wil molenspel spelen", "speel (een makkelijk|een moeilijk) molenspel", "speel molen", "molenspel"],
    ["molenspel", "molen"])

L["fr-FR"] = lang(
    "fr", "Moulin", ["moulin", "jeu du moulin", "le jeu du moulin", "marelle", "nine men's morris"],
    {"easy": ["facile", "pour les enfants"], "hard": ["difficile", "dur"]},
    ["aide", "comment on joue", "qu'est-ce que je dois faire", "règles"],
    ["où sont mes pions", "mes pions", "où suis-je"], ["où sont tes pions", "tes pions", "où es-tu"],
    ["répète", "redis-le", "qu'est-ce que tu as fait", "quel était ton coup", "ton coup"],
    ["combien de pions", "le score", "où j'en suis", "statut"],
    ["arrête de jouer", "quitte le jeu", "je veux arrêter", "mets le jeu en pause", "arrête le jeu"],
    ["recommence", "depuis le début", "nouvelle partie"],
    says("Bienvenue au jeu du Moulin !", "Bon retour au jeu du Moulin.", "La partie est sauvegardée. Dis joue au Moulin pour continuer.",
         "{items} et {last}", "aucun",
         "Tu joues les blancs, je joue les noirs, et tu commences. Les points sont numérotés de 1 à 24, rangée par rangée, comme à l'écran. D'abord, nous posons nos neuf pions, un à la fois. Ensuite, nous les déplaçons le long des lignes. Trois en ligne font un moulin, et on prend alors un pion de l'autre. Tu joues sur un vrai plateau ? Alors déplace mes pions comme je le dis.",
         "Il te reste {hand} pions à poser. Où en poses-tu un ?", "À toi : dis d'où à où, par exemple de 7 à 8.",
         "Il te reste trois pions, tu peux donc sauter : dis d'où vers n'importe quel point libre.",
         "Il te reste trois pions - maintenant tu peux sauter sur n'importe quel point libre.",
         ["Je pose sur {to}.", "Je prends {to}."], "Je vais de {frm} à {to}.", "Moulin ! Je prends ton pion sur {take}.",
         "Un moulin ! Lequel de mes pions prends-tu ?", "Tu prends mon pion sur {p}.", "{p} n'est pas libre.",
         "Il n'y a pas de pion à toi sur {p}.", "Il n'y a pas de pion à moi sur {p}.",
         "{frm} et {to} ne sont pas voisins - déplace-toi le long d'une ligne jusqu'au point suivant.",
         "Mon pion sur {p} est dans un moulin, tu ne peux pas le prendre. Prends-en un autre.",
         "Dis un point de 1 à 24.", "Dis d'où à où, par exemple de 7 à 8.", "Tu as {you} pions, j'en ai {me}.",
         "Tes pions sont sur {points}.", "Mes pions sont sur {points}.",
         ["Tu as gagné ! Bien joué - je ne peux plus bouger.", "Tu as gagné ! Un vrai maître du moulin."],
         "J'ai gagné ! C'était une belle partie - dis nouvelle partie pour en refaire une.",
         "Cinquante coups sans prise - c'est match nul.",
         "Poser : dis un point, par exemple 7. Déplacer : dis d'où à où, par exemple de 7 à 8. Prendre : après un moulin, dis lequel de mes pions tu prends. Tu peux aussi demander où sont mes pions, où sont les tiens, ou quel était mon coup."),
    panel("Toi", "Emkay", "à poser", "À toi", "Prends un pion !", "Tu as gagné !", "Emkay a gagné", "Match nul"),
    {"name": "Moulin", "description": "Le jeu du moulin contre Emkay, à la voix. Pose tes neuf pions, déplace-les le long des lignes, fais des moulins et prends les pions d'Emkay. Les points sont numérotés de 1 à 24 - joue à l'écran, ou sur ton propre plateau pendant qu'Emkay annonce ses coups. Dis \"joue au Moulin\".",
     "examples": ["joue au Moulin", "7", "de 7 à 8", "prends 15", "où sont tes pions", "quel était ton coup", "joue à un Moulin facile", "arrête de jouer"]},
    ["Moulin", "La partie", "Aucune partie sauvegardée – dis joue pour en commencer une.", "La partie est en cours.", "Jouer sur l'appareil", "Elle démarre sur l'appareil.", "Recommencer", "La partie sauvegardée est supprimée.", "Supprimer la partie sauvegardée ?", "Arrêter la partie", "Réglages", "Afficher les images", "Orientation de l'écran", "Comme l'écran est posé", "Portrait", "Paysage", "Pions (toi – Emkay)", "Niveau"],
    ["joue au moulin", "jouons au moulin", "lance le jeu du moulin", "recommence le moulin", "continue le moulin", "je veux jouer au moulin",
     "joue à (un moulin facile|un moulin difficile)", "joue au jeu du moulin", "jeu du moulin"],
    ["moulin", "jeu du moulin"])

L["es-ES"] = lang(
    "es", "Molino", ["molino", "juego del molino", "el juego del molino", "nine men's morris"],
    {"easy": ["fácil", "facil", "para niños"], "hard": ["difícil", "dificil"]},
    ["ayuda", "cómo se juega", "qué tengo que hacer", "reglas"],
    ["dónde están mis fichas", "mis fichas", "dónde estoy"], ["dónde están tus fichas", "tus fichas", "dónde estás"],
    ["repite", "dilo otra vez", "qué has hecho", "cuál fue tu jugada", "tu jugada"],
    ["cuántas fichas", "marcador", "cómo voy", "estado"],
    ["deja de jugar", "sal del juego", "quiero parar", "pausa el juego", "para el juego"],
    ["empieza de nuevo", "desde el principio", "juego nuevo"],
    says("¡Bienvenido al Molino!", "Bienvenido de nuevo al Molino.", "La partida está guardada. Di juega al Molino para seguir.",
         "{items} y {last}", "ninguna",
         "Tú juegas con blancas, yo con negras, y empiezas tú. Los puntos están numerados del 1 al 24, fila por fila, como en la pantalla. Primero colocamos nuestras nueve fichas, una a una. Luego las movemos por las líneas. Tres en línea es un molino, y entonces se quita una ficha del otro. ¿Juegas en un tablero de verdad? Entonces mueve mis fichas como yo diga.",
         "Te quedan {hand} fichas por colocar. ¿Dónde pones una?", "Tu jugada: di de dónde a dónde, por ejemplo de 7 a 8.",
         "Te quedan tres fichas, así que puedes saltar: di de dónde a cualquier punto libre.",
         "Te quedan tres fichas - ahora puedes saltar a cualquier punto libre.",
         ["Coloco en {to}.", "Me quedo con {to}."], "Muevo de {frm} a {to}.", "¡Molino! Te quito la ficha de {take}.",
         "¡Un molino! ¿Qué ficha mía quitas?", "Me quitas la ficha de {p}.", "{p} no está libre.",
         "No tienes ninguna ficha en {p}.", "No tengo ninguna ficha en {p}.",
         "{frm} y {to} no están juntos - muévete por una línea al punto siguiente.",
         "Mi ficha de {p} está en un molino, no la puedes quitar. Quita otra.",
         "Di un punto del 1 al 24.", "Di de dónde a dónde, por ejemplo de 7 a 8.", "Tú tienes {you} fichas, yo tengo {me}.",
         "Tus fichas están en {points}.", "Mis fichas están en {points}.",
         ["¡Has ganado! Bien jugado - ya no puedo mover.", "¡Has ganado! Un auténtico maestro del molino."],
         "¡He ganado! Ha sido una buena partida - di juego nuevo para otra.",
         "Cincuenta jugadas sin quitar ninguna ficha - es empate.",
         "Colocar: di un punto, por ejemplo 7. Mover: di de dónde a dónde, por ejemplo de 7 a 8. Quitar: después de un molino, di qué ficha mía quitas. También puedes preguntar dónde están mis fichas, dónde están las tuyas, o cuál fue mi jugada."),
    panel("Tú", "Emkay", "por colocar", "Tu turno", "¡Quita una ficha!", "¡Has ganado!", "Emkay ha ganado", "Empate"),
    {"name": "Molino", "description": "El juego del molino contra Emkay con la voz. Coloca tus nueve fichas, muévelas por las líneas, haz molinos y quita las fichas de Emkay. Los puntos están numerados del 1 al 24 - juega en la pantalla, o en tu propio tablero mientras Emkay dice sus jugadas. Di \"juega al Molino\".",
     "examples": ["juega al Molino", "7", "de 7 a 8", "quita la 15", "dónde están tus fichas", "cuál fue tu jugada", "juega a un Molino fácil", "deja de jugar"]},
    ["Molino", "La partida", "No hay partida guardada – di juega para empezar una.", "La partida está en curso.", "Jugar en el dispositivo", "Empieza en el dispositivo.", "Empezar de nuevo", "La partida guardada se ha borrado.", "¿Borrar la partida guardada?", "Parar la partida", "Ajustes", "Mostrar imágenes", "Orientación de la pantalla", "Según la pantalla", "Vertical", "Horizontal", "Fichas (tú – Emkay)", "Nivel"],
    ["juega al molino", "vamos a jugar al molino", "empieza el molino", "empieza el molino de nuevo", "continúa el molino",
     "quiero jugar al molino", "juega a (un molino fácil|un molino difícil)", "juega al juego del molino", "molino"],
    ["molino", "juego del molino"])

L["it-IT"] = lang(
    "it", "Mulino", ["mulino", "filetto", "il gioco del mulino", "tria", "nine men's morris"],
    {"easy": ["facile", "per bambini"], "hard": ["difficile"]},
    ["aiuto", "come si gioca", "cosa devo fare", "regole"],
    ["dove sono le mie pedine", "le mie pedine", "dove sono io"], ["dove sono le tue pedine", "le tue pedine", "dove sei"],
    ["ripeti", "dillo ancora", "cosa hai fatto", "qual era la tua mossa", "la tua mossa"],
    ["quante pedine", "punteggio", "come sto andando", "stato"],
    ["smetti di giocare", "esci dal gioco", "voglio smettere", "metti in pausa il gioco", "ferma il gioco"],
    ["ricomincia", "dall'inizio", "nuova partita"],
    says("Benvenuto al Mulino!", "Bentornato al Mulino.", "La partita è salvata. Di' gioca a Mulino per continuare.",
         "{items} e {last}", "nessuna",
         "Tu giochi il bianco, io il nero, e cominci tu. I punti sono numerati da 1 a 24, riga per riga, come sullo schermo. Prima mettiamo le nostre nove pedine, una alla volta. Poi le spostiamo lungo le linee. Tre in fila fanno un mulino, e allora si toglie una pedina all'altro. Giochi su una scacchiera vera? Allora sposta le mie pedine come dico io.",
         "Hai ancora {hand} pedine da mettere. Dove ne metti una?", "Tocca a te: di' da dove a dove, per esempio da 7 a 8.",
         "Ti restano tre pedine, quindi puoi volare: di' da dove a un qualsiasi punto libero.",
         "Ti restano tre pedine - adesso puoi volare su qualsiasi punto libero.",
         ["Metto su {to}.", "Prendo {to}."], "Sposto da {frm} a {to}.", "Mulino! Ti tolgo la pedina su {take}.",
         "Un mulino! Quale mia pedina togli?", "Mi togli la pedina su {p}.", "{p} non è libero.",
         "Su {p} non c'è una tua pedina.", "Su {p} non c'è una mia pedina.",
         "{frm} e {to} non sono vicini - spostati lungo una linea fino al punto successivo.",
         "La mia pedina su {p} è in un mulino, non puoi toglierla. Togline un'altra.",
         "Di' un punto da 1 a 24.", "Di' da dove a dove, per esempio da 7 a 8.", "Tu hai {you} pedine, io ne ho {me}.",
         "Le tue pedine sono su {points}.", "Le mie pedine sono su {points}.",
         ["Hai vinto! Ben giocato - non posso più muovere.", "Hai vinto! Un vero maestro del mulino."],
         "Ho vinto! È stata una bella partita - di' nuova partita per un'altra.",
         "Cinquanta mosse senza togliere pedine - è patta.",
         "Mettere: di' un punto, per esempio 7. Spostare: di' da dove a dove, per esempio da 7 a 8. Togliere: dopo un mulino di' quale mia pedina togli. Puoi anche chiedere dove sono le mie pedine, dove sono le tue, o qual era la mia mossa."),
    panel("Tu", "Emkay", "da mettere", "Tocca a te", "Togli una pedina!", "Hai vinto!", "Emkay ha vinto", "Patta"),
    {"name": "Mulino", "description": "Il gioco del mulino contro Emkay con la voce. Metti le tue nove pedine, spostale lungo le linee, fai mulini e togli le pedine di Emkay. I punti sono numerati da 1 a 24 - gioca sullo schermo, o sulla tua tavola mentre Emkay dice le sue mosse. Di' \"gioca a Mulino\".",
     "examples": ["gioca a Mulino", "7", "da 7 a 8", "togli 15", "dove sono le tue pedine", "qual era la tua mossa", "gioca a un Mulino facile", "smetti di giocare"]},
    ["Mulino", "La partita", "Nessuna partita salvata – di' gioca per iniziarne una.", "La partita è in corso.", "Gioca sul dispositivo", "Parte sul dispositivo.", "Ricomincia", "La partita salvata è stata eliminata.", "Eliminare la partita salvata?", "Ferma la partita", "Impostazioni", "Mostra immagini", "Orientamento dello schermo", "Come sta lo schermo", "Verticale", "Orizzontale", "Pedine (tu – Emkay)", "Livello"],
    ["gioca a mulino", "giochiamo a mulino", "avvia mulino", "ricomincia mulino", "continua mulino", "voglio giocare a mulino",
     "gioca a (un mulino facile|un mulino difficile)", "gioca a filetto", "gioca al gioco del mulino", "mulino"],
    ["mulino", "filetto", "gioco del mulino"])

L["ca-ES"] = lang(
    "ca", "Marro", ["marro", "joc del marro", "el marro", "molí", "nine men's morris"],
    {"easy": ["fàcil", "facil", "per a nens"], "hard": ["difícil", "dificil"]},
    ["ajuda", "com es juga", "què he de fer", "regles"],
    ["on són les meves fitxes", "les meves fitxes", "on soc"], ["on són les teves fitxes", "les teves fitxes", "on ets"],
    ["repeteix", "torna-ho a dir", "què has fet", "quina ha estat la teva jugada", "la teva jugada"],
    ["quantes fitxes", "marcador", "com vaig", "estat"],
    ["deixa de jugar", "surt del joc", "vull parar", "posa el joc en pausa", "para el joc"],
    ["torna a començar", "des del principi", "joc nou"],
    says("Benvingut al Marro!", "Benvingut de nou al Marro.", "La partida està desada. Digues juga al Marro per continuar.",
         "{items} i {last}", "cap",
         "Tu jugues amb blanques, jo amb negres, i comences tu. Els punts estan numerats de l'1 al 24, fila per fila, com a la pantalla. Primer col·loquem les nostres nou fitxes, una a una. Després les movem per les línies. Tres en línia és un marro, i llavors es treu una fitxa de l'altre. Jugues en un tauler de veritat? Doncs mou les meves fitxes com jo digui.",
         "Et queden {hand} fitxes per col·locar. On en poses una?", "La teva jugada: digues d'on a on, per exemple de 7 a 8.",
         "Et queden tres fitxes, així que pots saltar: digues d'on a qualsevol punt lliure.",
         "Et queden tres fitxes - ara pots saltar a qualsevol punt lliure.",
         ["Col·loco a {to}.", "Em quedo {to}."], "Moc de {frm} a {to}.", "Marro! Et trec la fitxa de {take}.",
         "Un marro! Quina fitxa meva treus?", "Em treus la fitxa de {p}.", "{p} no està lliure.",
         "No tens cap fitxa a {p}.", "No tinc cap fitxa a {p}.",
         "{frm} i {to} no estan junts - mou-te per una línia fins al punt següent.",
         "La meva fitxa de {p} és en un marro, no la pots treure. Treu-ne una altra.",
         "Digues un punt de l'1 al 24.", "Digues d'on a on, per exemple de 7 a 8.", "Tu tens {you} fitxes, jo en tinc {me}.",
         "Les teves fitxes són a {points}.", "Les meves fitxes són a {points}.",
         ["Has guanyat! Ben jugat - ja no puc moure.", "Has guanyat! Un autèntic mestre del marro."],
         "He guanyat! Ha estat una bona partida - digues joc nou per una altra.",
         "Cinquanta jugades sense treure cap fitxa - és empat.",
         "Col·locar: digues un punt, per exemple 7. Moure: digues d'on a on, per exemple de 7 a 8. Treure: després d'un marro, digues quina fitxa meva treus. També pots preguntar on són les meves fitxes, on són les teves, o quina ha estat la meva jugada."),
    panel("Tu", "Emkay", "per col·locar", "Et toca", "Treu una fitxa!", "Has guanyat!", "L'Emkay ha guanyat", "Empat"),
    {"name": "Marro", "description": "El joc del marro contra l'Emkay amb la veu. Col·loca les teves nou fitxes, mou-les per les línies, fes marros i treu les fitxes de l'Emkay. Els punts estan numerats de l'1 al 24 - juga a la pantalla, o al teu propi tauler mentre l'Emkay diu les seves jugades. Digues \"juga al Marro\".",
     "examples": ["juga al Marro", "7", "de 7 a 8", "treu la 15", "on són les teves fitxes", "quina ha estat la teva jugada", "juga a un Marro fàcil", "deixa de jugar"]},
    ["Marro", "La partida", "No hi ha cap partida desada – digues juga per començar-ne una.", "La partida està en curs.", "Juga al dispositiu", "Comença al dispositiu.", "Torna a començar", "La partida desada s'ha esborrat.", "Esborrar la partida desada?", "Para la partida", "Configuració", "Mostra imatges", "Orientació de la pantalla", "Segons la pantalla", "Vertical", "Horitzontal", "Fitxes (tu – Emkay)", "Nivell"],
    ["juga al marro", "juguem al marro", "comença el marro", "torna a començar el marro", "continua el marro", "vull jugar al marro",
     "juga a (un marro fàcil|un marro difícil)", "juga al joc del marro", "marro"],
    ["marro", "joc del marro"])

if __name__ == "__main__":
    for code, data in L.items():
        write(ROOT, code, data)
