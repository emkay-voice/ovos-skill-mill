# <img src='https://raw.githubusercontent.com/emkay-voice/ovos-skill-mill/main/icon.png' card_color='#5B3A1E' width='50' height='50' style='vertical-align:bottom'/> Mill

**Mill (Nine Men's Morris) against Emkay, by voice.** Place your nine pieces, move them along the
lines, make mills and take Emkay's pieces. The points are numbered 1 to 24, so a move is just
*"7"* or *"from 7 to 8"*. Play on the screen – or on your own board, and move Emkay's pieces as it
says. Made for [Emkay](https://emkay.ai), works on any OpenVoiceOS.

<img src='https://raw.githubusercontent.com/emkay-voice/ovos-skill-mill/main/screenshot.png' alt='Mill on a lying screen' height='300'/> <img src='https://raw.githubusercontent.com/emkay-voice/ovos-skill-mill/main/screenshot-portrait.png' alt='Mill on a standing screen' height='300'/>

## Examples

```
"play Mill"                    "start Mill over"
"7"   "place on 7"             "from 7 to 8"     "take 15"
"where are your pieces?"       "where are mine?"   "what was your move?"
"how many pieces?"             "show the rules"    "help"
"play an easy Mill"            "play a hard Mill"
"stop playing"

"spil Mølle", "7", "fra 7 til 8", "tag 15", "hvor er dine brikker", "vis reglerne",
"stop spillet"                                                         (Danish)
```

While you play, everything you say goes to the game first – before any other skill – until you
say *stop* or *stop playing* (the game is saved), or a few minutes pass in silence.

## The rules

*"Show the rules"* puts them on the screen as a page of their own, and Emkay reads them. They are on
the skill's page in the control panel too.

- You play white, Emkay plays black, and you begin. The points are numbered 1 to 24, row by row:

  ```
  1 ----------- 2 ----------- 3
  |    4 ------ 5 ------ 6    |
  |    |    7 - 8 - 9    |    |
  10 - 11 - 12      13 - 14 - 15
  |    |   16 - 17 - 18  |    |
  |   19 ------ 20 ----- 21   |
  22 ---------- 23 ---------- 24
  ```

- First you each place nine pieces, one at a time, on empty points.
- Then you move a piece along a line to the next empty point.
- Three in a line is a **mill**: take one of the other's pieces – not one in a mill, unless all are.
- With three pieces left you may **fly** to any empty point.
- Fewer than three pieces, or no move, loses. Fifty moves without a piece taken is a draw.

## Emkay's play

Emkay looks ahead with a minimax search (alpha-beta): one move on *easy* (and it often just grabs),
three on *normal*, five on *hard*, within a couple of seconds. It always closes a mill it can, and
blocks yours. On the screen its last move is marked: a gold ring where it went, a dashed line from
where it came, and a red cross where it took one of your pieces.

## On a real board

Have a mill board at home? Play on it: say your moves, and move Emkay's pieces as it says
(*"I move from 4 to 5. Mill! I take your piece on 12."*). The screen shows the board as Emkay sees
it, numbered, so you can check that the two boards agree. Ask *"where are your pieces?"* if in doubt.

## "Play ..." and OCP

OpenVoiceOS lets its media player (OCP) answer every *play ...*. So Mill is a common play skill
too: when OCP searches for "Mill", the skill answers with the game (`MediaType.GAME`), and OCP hands
it over. When the game ends, OCP is told, so *pause*, *next* and *play* are the music's again.

## Saved as you go

After every turn the game is saved – on the device, and with My Emkay for your other devices too.
*Stop playing*, and *play Mill* goes on where you were. *Start Mill over* starts again.

## Pictures

A wooden board with its three squares and every point numbered, glossy white and black pieces, the
pieces still to place beside it, and whose turn it is. One plain SVG, so it shows on every screen,
the Mark II's too. On a standing screen – Emkay on a phone – the board stands too. There is no
background music: it is a game to think in.

## Settings

In the control panel (*Mill*, under Everyday): the game on now or the saved one, start it on the
device, start over, stop – and **Show pictures** and **Layout** (`auto`, `portrait`, `landscape`).

**Time to think** (`answer_seconds`, 60 seconds): your move is heard without the wake word,
however long you think – the listener's hybrid mode, through [ovos-patient-listening](https://github.com/emkay-voice/ovos-patient-listening). After a quiet while it says "take your time", then "are you
still there?", and then the game waits, saved, for the wake word.

## For developers

The rules and Emkay's play (`engine.py`) are plain Python with no OVOS in it:
`Game(new_game(), words).handle("from 7 to 8")`. The game is a small dict that is saved as JSON.
The words of each language are in `locale/<lang>/mill.json`; spoken numbers in every language are in
`spoken_numbers.py`. `boardgame.py` is what every board game of emkay-voice does the same way – OCP,
converse, stop, saving, the rules page, the screen and the control panel – and is the same file in
all of them.

## Languages

Catalan, Danish, Dutch, English, French, Galician, German, Italian, Norwegian (bokmål), Portuguese
(Brazil and Portugal), Spanish, Swedish and Basque. Everything except English and Danish is machine
translated and only loosely read through by a native Dane – corrections are very welcome.

## Category

**Entertainment**

## Tags

#game #boardgame #mill #strategy #emkay

## Questions and ideas

Ask, share an idea or show what you made in [Store & Skills](https://github.com/orgs/emkay-voice/discussions/categories/store-skills) in Emkay's discussions – reading needs no account. Something that doesn't work goes in this repo's [issues](https://github.com/emkay-voice/ovos-skill-mill/issues).

## License

Apache-2.0. Made by [emkay-voice](https://github.com/emkay-voice), maintained by Andreas Lorensen.
