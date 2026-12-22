import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk
import random

class CoinFlipApp(Gtk.Window):
    def __init__(self):
        super().__init__(title="Vaca Coin Flip")
        self.set_default_size(220, 180)
        self.set_border_width(10)

        vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        self.add(vbox)

        self.result_label = Gtk.Label()
        self.result_label.set_markup("<span font='DejaVu Sans 24'>Ready?</span>")
        vbox.pack_start(self.result_label, True, True, 0)

        button = Gtk.Button(label="Flip Coin")
        button.connect("clicked", self.on_button_clicked)
        vbox.pack_start(button, False, False, 0)

    def on_button_clicked(self, widget):
        result = random.choice(["Heads", "Tails"])
        self.result_label.set_markup(f"<span font='DejaVu Sans 24'>{result}</span>")

win = CoinFlipApp()
win.connect("destroy", Gtk.main_quit)
win.show_all()
Gtk.main()
