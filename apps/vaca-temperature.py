import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk, GdkPixbuf

class VacaTemperature(Gtk.Window):
    def __init__(self):
        Gtk.Window.__init__(self, title="Vaca Temperature")
        self.set_default_size(300, 100)
        
        vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        self.add(vbox)
        
        self.entry = Gtk.Entry()
        self.entry.set_placeholder_text("Enter temperature in Celsius")
        vbox.pack_start(self.entry, True, True, 0)
        
        self.label = Gtk.Label(label="Fahrenheit: ")
        vbox.pack_start(self.label, True, True, 0)
        
        self.entry.connect("activate", self.on_entry_activate)
    
    def on_entry_activate(self, entry):
        try:
            celsius = float(entry.get_text())
            fahrenheit = (celsius * 9/5) + 32
            self.label.set_text(f"Fahrenheit: {fahrenheit:.2f}")
        except ValueError:
            self.label.set_text("Invalid input")

win = VacaTemperature()
win.connect("destroy", Gtk.main_quit)
win.show_all()
for _w in Gtk.Window.list_toplevels():
    _w.connect("destroy", Gtk.main_quit)
Gtk.main()
