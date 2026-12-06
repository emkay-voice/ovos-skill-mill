# Copyright 2026 emkay-voice
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Mill (Nine Men's Morris) against Emkay, by voice.

"Play Mill" - you play white, Emkay plays black. The points are numbered 1
to 24, row by row, as on the screen: say "7" to place a piece, "from 7 to 8"
to move one, and after a mill which of Emkay's pieces you take. Emkay says
its moves - play on the screen, or on your own board and move Emkay's pieces
as it says. Easy, normal and hard. The game is saved as you go - also for
your other devices with My Emkay. Made for Emkay, works on any OpenVoiceOS."""
from .boardgame import BoardGameSkill, normalize
from .engine import Game, count, new_game
from .picture import compose


class MillSkill(BoardGameSkill):
    WORDS = "mill.json"
    VOC = "mill_skill"
    BUS = "mill"
    URI = "mill:game"
    ICON = "https://raw.githubusercontent.com/emkay-voice/ovos-skill-mill/main/icon.png"
    BACKGROUND = "#17110c"

    def _level(self, utterance):
        said = f" {normalize(utterance)} "
        for name, spoken in self._words().get("levels", {}).items():
            if any(f" {normalize(w)} " in said for w in spoken):
                return name
        return None

    def wants_new(self, utterance):
        return bool(utterance) and self._level(utterance) is not None

    def new_game(self, utterance=""):
        return new_game(self._level(utterance) or "normal")

    def make_game(self, g):
        return Game(g, self._words())

    def picture(self, game, portrait):
        return compose(game.g, game.words, game.words["title"], portrait=portrait)

    def panel_status(self, g):
        human, emkay = g["human"], "b" if g["human"] == "w" else "w"
        you = count(g["board"], human) + g["hand"][human]
        me = count(g["board"], emkay) + g["hand"][emkay]
        return {"pieces": f"{you} – {me}", "level": g["level"]}
