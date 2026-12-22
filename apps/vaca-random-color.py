import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk, Gdk
import random

class RandomColorApp(Gtk.Window):
    def __init__(self):
        Gtk.Window.__init__(self, title="Vaca Random Color")
        self.set_border_width(10)
        self.set_default_size(260, 180)

        vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        self.add(vbox)

        self.swatch = Gtk.Label(label="")
        self.swatch.set_size_request(200, 90)
        vbox.pack_start(self.swatch, True, True, 0)

        self.label = Gtk.Label(label="Press Show Color")
        vbox.pack_start(self.label, False, False, 0)

        self.button = Gtk.Button(label="Show Color")
        self.button.connect("clicked", self.on_button_clicked)
        vbox.pack_start(self.button, False, False, 0)

        self.provider = Gtk.CssProvider()
        self.swatch.get_style_context().add_provider(
            self.provider, Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION)

    def on_button_clicked(self, widget):
        r = random.randint(0, 255)
        g = random.randint(0, 255)
        b = random.randint(0, 255)
        hex_color = f"#{r:02x}{g:02x}{b:02x}"
        self.provider.load_from_data(
            f"label {{ background-color: {hex_color}; border-radius: 6px; }}".encode())
        self.label.set_text(f"Color: {hex_color} (R {r}, G {g}, B {b})")

win = RandomColorApp()
win.connect("destroy", Gtk.main_quit)
win.show_all()
Gtk.main()
