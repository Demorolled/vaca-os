import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk, GLib

class VacaCountdown(Gtk.Window):
    def __init__(self):
        Gtk.Window.__init__(self, title="Vaca Countdown")
        self.set_border_width(20)
        self.set_default_size(200, 140)

        vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        self.add(vbox)

        self.label = Gtk.Label(label="60")
        vbox.pack_start(self.label, True, True, 0)

        buttons = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
        vbox.pack_start(buttons, False, False, 0)

        start_button = Gtk.Button(label="Start")
        start_button.connect("clicked", self.on_start_clicked)
        buttons.pack_start(start_button, True, True, 0)

        reset_button = Gtk.Button(label="Reset")
        reset_button.connect("clicked", self.on_reset_clicked)
        buttons.pack_start(reset_button, True, True, 0)

        self.countdown = 60
        self.timeout_id = None

    def on_start_clicked(self, widget):
        if not self.timeout_id and self.countdown > 0:
            self.timeout_id = GLib.timeout_add(1000, self.tick)

    def on_reset_clicked(self, widget):
        if self.timeout_id:
            GLib.source_remove(self.timeout_id)
            self.timeout_id = None
        self.countdown = 60
        self.label.set_text("60")

    def tick(self):
        self.countdown -= 1
        self.label.set_text(str(self.countdown) if self.countdown > 0 else "Done!")
        if self.countdown <= 0:
            self.timeout_id = None
            return False
        return True

win = VacaCountdown()
win.connect("destroy", Gtk.main_quit)
win.show_all()
Gtk.main()
