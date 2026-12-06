"""The rules page of Mill in every language (machine translated but English and Danish)."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

R = {
 "en-US": (["show the rules", "what are the rules", "the rules"], "Rules", [
   "You play white, Emkay plays black, and you begin. The points are numbered 1 to 24, as on the screen.",
   "First you each place nine pieces, one at a time, on empty points: say a point, like 7.",
   "Then you move a piece along a line to the next empty point: say from 7 to 8.",
   "Three in a line is a mill: take one of the other's pieces - not one in a mill, unless all are.",
   "With three pieces left you may fly to any empty point.",
   "Fewer than three pieces, or no move, loses. Fifty moves without a piece taken is a draw.",
   "On a real board: move Emkay's pieces as it says."]),
 "da-DK": (["vis reglerne", "hvad er reglerne", "reglerne"], "Regler", [
   "Du spiller hvid, Emkay spiller sort, og du begynder. Punkterne har numrene 1 til 24, som på skærmen.",
   "Først lægger I hver ni brikker, én ad gangen, på tomme punkter: sig et punkt, fx 7.",
   "Så flytter man en brik langs en streg til næste tomme punkt: sig fra 7 til 8.",
   "Tre på stribe er en mølle: tag en af den andens brikker - ikke en i en mølle, medmindre alle er det.",
   "Med tre brikker tilbage må man flyve til et hvilket som helst tomt punkt.",
   "Færre end tre brikker, eller intet træk, taber. Halvtreds træk uden at en brik tages er uafgjort.",
   "På et rigtigt bræt: flyt Emkays brikker, som den siger."]),
 "de-DE": (["zeig die regeln", "was sind die regeln", "die regeln"], "Regeln", [
   "Du spielst Weiß, Emkay spielt Schwarz, und du fängst an. Die Punkte sind von 1 bis 24 nummeriert, wie auf dem Bildschirm.",
   "Zuerst setzt jeder neun Steine, einen nach dem anderen, auf freie Punkte: sag einen Punkt, zum Beispiel 7.",
   "Dann zieht man einen Stein entlang einer Linie zum nächsten freien Punkt: sag von 7 nach 8.",
   "Drei in einer Reihe sind eine Mühle: nimm einen Stein des anderen - keinen aus einer Mühle, außer alle stehen in Mühlen.",
   "Mit drei Steinen darf man auf jeden freien Punkt springen.",
   "Weniger als drei Steine oder kein Zug verliert. Fünfzig Züge ohne geschlagenen Stein sind unentschieden.",
   "Auf einem echten Brett: zieh Emkays Steine, wie es sagt."]),
 "nl-NL": (["laat de regels zien", "wat zijn de regels", "de regels"], "Regels", [
   "Jij speelt wit, Emkay speelt zwart, en jij begint. De punten zijn genummerd van 1 tot 24, zoals op het scherm.",
   "Eerst zet ieder negen stenen, één voor één, op lege punten: zeg een punt, bijvoorbeeld 7.",
   "Dan schuif je een steen langs een lijn naar het volgende lege punt: zeg van 7 naar 8.",
   "Drie op een rij is een molen: pak een steen van de ander - niet een in een molen, tenzij alle stenen in een molen staan.",
   "Met drie stenen over mag je naar elk leeg punt springen.",
   "Minder dan drie stenen, of geen zet, is verloren. Vijftig zetten zonder dat er een steen gepakt wordt is gelijkspel.",
   "Op een echt bord: verzet Emkays stenen zoals hij zegt."]),
 "fr-FR": (["montre les règles", "quelles sont les règles", "les règles"], "Règles", [
   "Tu joues les blancs, Emkay les noirs, et tu commences. Les points sont numérotés de 1 à 24, comme à l'écran.",
   "D'abord, chacun pose neuf pions, un à la fois, sur des points libres : dis un point, par exemple 7.",
   "Ensuite, on déplace un pion le long d'une ligne jusqu'au point libre suivant : dis de 7 à 8.",
   "Trois en ligne font un moulin : prends un pion de l'autre - pas un pion d'un moulin, sauf s'ils y sont tous.",
   "Avec trois pions, on peut sauter sur n'importe quel point libre.",
   "Moins de trois pions, ou aucun coup possible, c'est perdu. Cinquante coups sans prise, c'est match nul.",
   "Sur un vrai plateau : déplace les pions d'Emkay comme il le dit."]),
 "es-ES": (["enseña las reglas", "cuáles son las reglas", "las reglas"], "Reglas", [
   "Tú juegas con blancas, Emkay con negras, y empiezas tú. Los puntos están numerados del 1 al 24, como en la pantalla.",
   "Primero cada uno coloca nueve fichas, una a una, en puntos libres: di un punto, por ejemplo 7.",
   "Luego se mueve una ficha por una línea al siguiente punto libre: di de 7 a 8.",
   "Tres en línea es un molino: quita una ficha del otro - no una de un molino, salvo que todas lo estén.",
   "Con tres fichas se puede saltar a cualquier punto libre.",
   "Menos de tres fichas, o ninguna jugada, pierde. Cincuenta jugadas sin quitar ficha es empate.",
   "En un tablero de verdad: mueve las fichas de Emkay como diga."]),
 "it-IT": (["mostra le regole", "quali sono le regole", "le regole"], "Regole", [
   "Tu giochi il bianco, Emkay il nero, e cominci tu. I punti sono numerati da 1 a 24, come sullo schermo.",
   "Prima ognuno mette nove pedine, una alla volta, su punti liberi: di' un punto, per esempio 7.",
   "Poi si sposta una pedina lungo una linea al punto libero successivo: di' da 7 a 8.",
   "Tre in fila fanno un mulino: togli una pedina all'altro - non una di un mulino, a meno che lo siano tutte.",
   "Con tre pedine si può volare su qualsiasi punto libero.",
   "Meno di tre pedine, o nessuna mossa, perde. Cinquanta mosse senza togliere pedine è patta.",
   "Su una tavola vera: sposta le pedine di Emkay come dice."]),
 "ca-ES": (["mostra les regles", "quines són les regles", "les regles"], "Regles", [
   "Tu jugues amb blanques, l'Emkay amb negres, i comences tu. Els punts estan numerats de l'1 al 24, com a la pantalla.",
   "Primer cadascú col·loca nou fitxes, una a una, en punts lliures: digues un punt, per exemple 7.",
   "Després es mou una fitxa per una línia fins al següent punt lliure: digues de 7 a 8.",
   "Tres en línia és un marro: treu una fitxa de l'altre - no una d'un marro, tret que ho siguin totes.",
   "Amb tres fitxes es pot saltar a qualsevol punt lliure.",
   "Menys de tres fitxes, o cap jugada, perd. Cinquanta jugades sense treure cap fitxa és empat.",
   "En un tauler de veritat: mou les fitxes de l'Emkay com digui."]),
 "pt-BR": (["mostre as regras", "quais são as regras", "as regras"], "Regras", [
   "Você joga com as brancas, a Emkay com as pretas, e você começa. Os pontos são numerados de 1 a 24, como na tela.",
   "Primeiro cada um coloca nove peças, uma de cada vez, em pontos vazios: diga um ponto, por exemplo 7.",
   "Depois se move uma peça por uma linha até o próximo ponto vazio: diga de 7 para 8.",
   "Três em linha é uma trilha: tire uma peça do outro - não uma de uma trilha, a menos que todas estejam.",
   "Com três peças, pode-se voar para qualquer ponto vazio.",
   "Menos de três peças, ou nenhuma jogada, perde. Cinquenta jogadas sem tirar peça é empate.",
   "Num tabuleiro de verdade: mova as peças da Emkay como ela disser."]),
 "pt-PT": (["mostra as regras", "quais são as regras", "as regras"], "Regras", [
   "Tu jogas com as brancas, a Emkay com as pretas, e começas tu. Os pontos estão numerados de 1 a 24, como no ecrã.",
   "Primeiro cada um coloca nove peças, uma de cada vez, em pontos vazios: diz um ponto, por exemplo 7.",
   "Depois move-se uma peça por uma linha até ao ponto vazio seguinte: diz de 7 para 8.",
   "Três em linha é um moinho: tira uma peça ao outro - não uma de um moinho, a não ser que todas estejam.",
   "Com três peças, pode-se voar para qualquer ponto vazio.",
   "Menos de três peças, ou nenhuma jogada, perde. Cinquenta jogadas sem tirar peça é empate.",
   "Num tabuleiro a sério: move as peças da Emkay como ela disser."]),
 "gl-ES": (["amosa as regras", "cales son as regras", "as regras"], "Regras", [
   "Ti xogas coas brancas, Emkay coas negras, e comezas ti. Os puntos están numerados do 1 ao 24, como na pantalla.",
   "Primeiro cada un coloca nove fichas, unha a unha, en puntos libres: di un punto, por exemplo 7.",
   "Despois móvese unha ficha por unha liña ata o seguinte punto libre: di de 7 a 8.",
   "Tres en liña é un muíño: quita unha ficha do outro - non unha dun muíño, agás que o estean todas.",
   "Con tres fichas pódese voar a calquera punto libre.",
   "Menos de tres fichas, ou ningunha xogada, perde. Cincuenta xogadas sen quitar ficha é empate.",
   "Nun taboleiro de verdade: move as fichas de Emkay como diga."]),
 "eu-ES": (["erakutsi arauak", "zeintzuk dira arauak", "arauak"], "Arauak", [
   "Zuk zuriekin jokatzen duzu, Emkayk beltzekin, eta zu hasten zara. Puntuak 1etik 24ra zenbakituta daude, pantailan bezala.",
   "Lehenik bakoitzak bederatzi fitxa jartzen ditu, banan-banan, puntu hutsetan: esan puntu bat, adibidez 7.",
   "Gero fitxa bat lerro batean zehar hurrengo puntu hutsera mugitzen da: esan 7tik 8ra.",
   "Hiru lerroan errota da: kendu bestearen fitxa bat - ez errota bateko bat, denak errotan ez badaude.",
   "Hiru fitxa geratzen direnean, edozein puntu hutsera hega egin daiteke.",
   "Hiru fitxa baino gutxiago, edo mugimendurik ez, galtzen du. Berrogeita hamar mugimendu fitxarik kendu gabe berdinketa da.",
   "Benetako taula batean: mugitu Emkayren fitxak berak esaten duen bezala."]),
 "sv-SE": (["visa reglerna", "vad är reglerna", "reglerna"], "Regler", [
   "Du spelar vit, Emkay spelar svart, och du börjar. Punkterna är numrerade 1 till 24, som på skärmen.",
   "Först lägger var och en nio pjäser, en i taget, på tomma punkter: säg en punkt, till exempel 7.",
   "Sedan flyttar man en pjäs längs en linje till nästa tomma punkt: säg från 7 till 8.",
   "Tre i rad är en kvarn: ta en av den andres pjäser - inte en i en kvarn, om inte alla är det.",
   "Med tre pjäser kvar får man flyga till vilken tom punkt som helst.",
   "Färre än tre pjäser, eller inget drag, förlorar. Femtio drag utan att en pjäs tas är oavgjort.",
   "På ett riktigt bräde: flytta Emkays pjäser som den säger."]),
 "nb-NO": (["vis reglene", "hva er reglene", "reglene"], "Regler", [
   "Du spiller hvit, Emkay spiller svart, og du begynner. Punktene har numrene 1 til 24, som på skjermen.",
   "Først legger hver ni brikker, én om gangen, på tomme punkter: si et punkt, for eksempel 7.",
   "Så flytter man en brikke langs en strek til neste tomme punkt: si fra 7 til 8.",
   "Tre på rad er en mølle: ta en av den andres brikker - ikke en i en mølle, med mindre alle er det.",
   "Med tre brikker igjen kan man fly til et hvilket som helst tomt punkt.",
   "Færre enn tre brikker, eller ingen trekk, taper. Femti trekk uten at en brikke tas er uavgjort.",
   "På et ekte brett: flytt Emkays brikker slik den sier."]),
}

if __name__ == "__main__":
    for lang, (q, heading, page) in R.items():
        f = ROOT / "locale" / lang / "mill.json"
        if not f.exists():
            continue
        d = json.loads(f.read_text(encoding="utf-8"))
        d["help"] = [h for h in d["help"] if h not in q]
        d["rules_q"], d["rules_heading"], d["rules_page"] = q, heading, page
        f.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print("rules", lang)
