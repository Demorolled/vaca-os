import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk
import random

class NumberGuessApp(Gtk.Window):
    def __init__(self):
        Gtk.Window.__init__(self, title="Vaca Number Guess")
        self.set_default_size(300, 220)
        self.set_border_width(10)

        vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        self.add(vbox)

        self.label = Gtk.Label(label="Guess a number between 1 and 100")
        vbox.pack_start(self.label, True, True, 0)

        self.entry = Gtk.Entry()
        self.entry.connect("activate", self.on_submit_clicked)
        vbox.pack_start(self.entry, False, False, 0)

        self.button = Gtk.Button(label="Submit")
        self.button.connect("clicked", self.on_submit_clicked)
        vbox.pack_start(self.button, False, False, 0)

        self.result_label = Gtk.Label(label="")
        vbox.pack_start(self.result_label, False, False, 0)

        self.new_button = Gtk.Button(label="New Game")
        self.new_button.connect("clicked", self.on_new_clicked)
        vbox.pack_start(self.new_button, False, False, 0)

        self.tries = 0
        self.secret_number = random.randint(1, 100)

    def on_submit_clicked(self, widget):
        try:
            guess = int(self.entry.get_text())
        except ValueError:
            self.result_label.set_text("Invalid input. Enter a number.")
            return
        self.tries += 1
        if guess < self.secret_number:
            self.result_label.set_text(f"Too low! Tries: {self.tries}")
        elif guess > self.secret_number:
            self.result_label.set_text(f"Too high! Tries: {self.tries}")
        else:
            self.result_label.set_text(f"Correct! You found it in {self.tries} tries.")
        self.entry.set_text("")

    def on_new_clicked(self, widget):
        self.secret_number = random.randint(1, 100)
        self.tries = 0
        self.result_label.set_text("")
        self.entry.set_text("")
        self.label.set_text("Guess a number between 1 and 100")

win = NumberGuessApp()
win.connect("destroy", Gtk.main_quit)
win.show_all()
Gtk.main()
