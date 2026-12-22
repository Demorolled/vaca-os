import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk, Gdk, GLib

class VacaClock(Gtk.Window):
    def __init__(self):
        super().__init__(title="Vaca Clock")
        self.set_border_width(10)
        self.label = Gtk.Label(label="", halign=Gtk.Align.CENTER, valign=Gtk.Align.CENTER)
        self.add(self.label)
        GLib.timeout_add_seconds(1, self.update_time)

    def update_time(self):
        current_time = GLib.DateTime.new_now_local().format("%H:%M:%S %d-%m-%Y")
        self.label.set_text(current_time)
        return True

win = VacaClock()
win.connect("destroy", Gtk.main_quit)
win.show_all()
for _w in Gtk.Window.list_toplevels():
    _w.connect("destroy", Gtk.main_quit)
Gtk.main()
