import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk, GLib
import random

class MemoryGame(Gtk.Window):
    def __init__(self):
        super().__init__(title="Vaca Memory Game")
        self.set_default_size(320, 220)
        self.set_border_width(10)
        self.colors = ["red", "green", "blue", "yellow"]
        self.sequence = []
        self.player_sequence = []
        self.score = 0
        self.showing = False

        vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8)
        self.add(vbox)

        self.label = Gtk.Label(label="Press Start")
        self.label.set_line_wrap(True)
        vbox.pack_start(self.label, True, True, 0)

        buttons = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
        vbox.pack_start(buttons, False, False, 0)
        self.buttons = []
        for color in self.colors:
            button = Gtk.Button(label=color)
            button.connect("clicked", self.on_button_clicked)
            button.set_sensitive(False)
            buttons.pack_start(button, True, True, 0)
            self.buttons.append(button)

        self.start_button = Gtk.Button(label="Start")
        self.start_button.connect("clicked", self.on_start_clicked)
        vbox.pack_start(self.start_button, False, False, 0)

    def new_round(self):
        length = min(2 + self.score, 6)
        self.sequence = [random.choice(self.colors) for _ in range(length)]
        self.player_sequence = []
        self.showing = True
        for b in self.buttons:
            b.set_sensitive(False)
        self.label.set_text("Remember: " + " - ".join(self.sequence))
        GLib.timeout_add_seconds(2, self.hide_sequence)

    def hide_sequence(self):
        if self.showing:
            self.showing = False
            self.label.set_text("Click the buttons in the same order")
            for b in self.buttons:
                b.set_sensitive(True)
        return False

    def on_start_clicked(self, button):
        self.score = 0
        self.start_button.set_label("Restart")
        self.new_round()

    def on_button_clicked(self, button):
        if self.showing:
            return
        self.player_sequence.append(button.get_label())
        pos = len(self.player_sequence) - 1
        if self.sequence[pos] != self.player_sequence[pos]:
            self.label.set_text(f"Wrong! Score: {self.score}. Press Start to play again.")
            for b in self.buttons:
                b.set_sensitive(False)
            return
        if len(self.player_sequence) == len(self.sequence):
            self.score += 1
            self.new_round()

win = MemoryGame()
win.connect("destroy", Gtk.main_quit)
win.show_all()
Gtk.main()
