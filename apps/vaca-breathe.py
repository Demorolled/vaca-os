import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk, Gdk, GLib

class VacaBreathe(Gtk.Window):
    def __init__(self):
        Gtk.Window.__init__(self, title="Vaca Breathe")
        self.set_default_size(200, 100)
        self.set_border_width(10)

        self.label = Gtk.Label(label="Inhale...")
        self.add(self.label)

        self.breath_cycle = ["Inhale...", "Hold for 5 seconds...", "Exhale...", "Hold for 5 seconds..."]
        self.current_breath = 0
        self.breath_timer = None

        self.connect("destroy", Gtk.main_quit)

    def start_breath_cycle(self):
        self.breath_timer = GLib.timeout_add_seconds(4, self.update_breath)

    def update_breath(self):
        self.label.set_text(self.breath_cycle[self.current_breath])
        self.current_breath = (self.current_breath + 1) % len(self.breath_cycle)
        return True

    def on_window_show(self, widget):
        self.start_breath_cycle()

win = VacaBreathe()
win.connect("show", win.on_window_show)
win.show_all()
for _w in Gtk.Window.list_toplevels():
    _w.connect("destroy", Gtk.main_quit)
Gtk.main()
