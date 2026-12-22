import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk
import random

class RockPaperScissors(Gtk.Window):
    def __init__(self):
        Gtk.Window.__init__(self, title="Vaca Rock Paper Scissors")
        self.set_default_size(300, 220)
        self.set_border_width(10)

        vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        self.add(vbox)

        self.label = Gtk.Label(label="Choose rock, paper, or scissors:")
        self.label.set_line_wrap(True)
        vbox.pack_start(self.label, True, True, 0)

        self.buttons = Gtk.ButtonBox(orientation=Gtk.Orientation.HORIZONTAL)
        self.buttons.set_layout(Gtk.ButtonBoxStyle.EXPAND)
        vbox.pack_start(self.buttons, False, False, 0)

        for name in ("Rock", "Paper", "Scissors"):
            button = Gtk.Button(label=name)
            button.connect("clicked", self.on_choice, name.lower())
            self.buttons.add(button)

        self.wins = 0
        self.losses = 0
        self.score_label = Gtk.Label(label="")
        vbox.pack_start(self.score_label, False, False, 0)

    def on_choice(self, widget, player):
        computer = random.choice(["rock", "paper", "scissors"])
        if player == computer:
            result = "It's a tie."
        elif (player, computer) in (("rock", "scissors"), ("paper", "rock"), ("scissors", "paper")):
            self.wins += 1
            result = "You win!"
        else:
            self.losses += 1
            result = "Computer wins."
        self.label.set_text(f"You chose {player}. Computer chose {computer}. {result}")
        self.score_label.set_text(f"Score: {self.wins} wins, {self.losses} losses")

win = RockPaperScissors()
win.connect("destroy", Gtk.main_quit)
win.show_all()
Gtk.main()
