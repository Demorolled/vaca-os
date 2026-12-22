import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk

class BaseConverter(Gtk.Window):
    def __init__(self):
        Gtk.Window.__init__(self, title="Vaca Base Converter")
        self.set_default_size(300, 200)

        vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        self.add(vbox)

        self.entry = Gtk.Entry()
        vbox.pack_start(self.entry, True, True, 0)

        self.button_dec_to_hex = Gtk.Button(label="Convert to Hex")
        self.button_dec_to_hex.connect("clicked", self.on_dec_to_hex_clicked)
        vbox.pack_start(self.button_dec_to_hex, True, True, 0)

        self.button_hex_to_dec = Gtk.Button(label="Convert to Dec")
        self.button_hex_to_dec.connect("clicked", self.on_hex_to_dec_clicked)
        vbox.pack_start(self.button_hex_to_dec, True, True, 0)

        self.label_result = Gtk.Label(label="")
        vbox.pack_start(self.label_result, True, True, 0)

    def on_dec_to_hex_clicked(self, widget):
        try:
            dec_value = int(self.entry.get_text())
            hex_value = hex(dec_value)
            self.label_result.set_text(f"Hex: {hex_value}")
        except ValueError:
            self.label_result.set_text("Invalid input")

    def on_hex_to_dec_clicked(self, widget):
        try:
            hex_value = self.entry.get_text()
            dec_value = int(hex_value, 16)
            self.label_result.set_text(f"Dec: {dec_value}")
        except ValueError:
            self.label_result.set_text("Invalid input")

win = BaseConverter()
win.connect("destroy", Gtk.main_quit)
win.show_all()
for _w in Gtk.Window.list_toplevels():
    _w.connect("destroy", Gtk.main_quit)
Gtk.main()
