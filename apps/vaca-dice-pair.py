import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk
import random

FACES = {1: "\u2680", 2: "\u2681", 3: "\u2682", 4: "\u2683", 5: "\u2684", 6: "\u2685"}

class DicePairApp(Gtk.Window):
    def __init__(self):
        super().__init__(title="Vaca Dice Pair")
        self.set_default_size(260, 180)
        self.set_border_width(10)

        vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        self.add(vbox)

        self.dice_label = Gtk.Label(label="? ?")
        self.dice_label.set_markup("<span font='DejaVu Sans 64'>&#x2680; &#x2680;</span>")
        vbox.pack_start(self.dice_label, True, True, 0)

        self.total_label = Gtk.Label(label="Roll the dice")
        vbox.pack_start(self.total_label, True, True, 0)

        roll_button = Gtk.Button(label="Roll Dice")
        roll_button.connect("clicked", self.on_roll_clicked)
        vbox.pack_start(roll_button, False, False, 0)

    def on_roll_clicked(self, button):
        dice1 = random.randint(1, 6)
        dice2 = random.randint(1, 6)
        self.dice_label.set_markup(
            f"<span font='DejaVu Sans 64'>{FACES[dice1]} {FACES[dice2]}</span>")
        self.total_label.set_text(f"You rolled {dice1} and {dice2}, total {dice1 + dice2}")

win = DicePairApp()
win.connect("destroy", Gtk.main_quit)
win.show_all()
Gtk.main()
