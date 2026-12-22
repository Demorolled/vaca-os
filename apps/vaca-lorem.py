import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk

class VacaLorem(Gtk.Window):
    def __init__(self):
        Gtk.Window.__init__(self, title="Vaca Lorem")
        self.set_default_size(400, 200)
        label = Gtk.Label(label="Lorem ipsum dolor sit amet, consectetur adipiscing elit.")
        self.add(label)

win = VacaLorem()
win.connect("destroy", Gtk.main_quit)
win.show_all()
for _w in Gtk.Window.list_toplevels():
    _w.connect("destroy", Gtk.main_quit)
Gtk.main()
