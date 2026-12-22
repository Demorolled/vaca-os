import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk, GdkPixbuf

class UnitConverter(Gtk.Window):
    def __init__(self):
        Gtk.Window.__init__(self, title="Vaca Unit Converter")
        self.set_default_size(200, 100)
        self.connect("destroy", Gtk.main_quit)

        vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        self.add(vbox)

        self.entry = Gtk.Entry()
        vbox.pack_start(self.entry, True, True, 0)

        self.label = Gtk.Label(label="Miles: ")
        vbox.pack_start(self.label, True, True, 0)

        self.entry.connect("activate", self.on_convert)

    def on_convert(self, widget):
        try:
            kilometers = float(self.entry.get_text())
            miles = kilometers * 0.621371
            self.label.set_text(f"Miles: {miles:.2f}")
        except ValueError:
            self.label.set_text("Invalid input")

win = UnitConverter()
win.show_all()
for _w in Gtk.Window.list_toplevels():
    _w.connect("destroy", Gtk.main_quit)
Gtk.main()
