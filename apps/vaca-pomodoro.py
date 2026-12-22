import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk, GLib

class PomodoroApp(Gtk.Window):
    def __init__(self):
        Gtk.Window.__init__(self, title="Vaca Pomodoro")
        self.set_border_width(10)
        self.set_default_size(200, 100)

        vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        self.add(vbox)

        self.label = Gtk.Label(label="25:00")
        vbox.pack_start(self.label, True, True, 0)

        start_button = Gtk.Button(label="Start")
        start_button.connect("clicked", self.on_start_clicked)
        vbox.pack_start(start_button, True, True, 0)

        reset_button = Gtk.Button(label="Reset")
        reset_button.connect("clicked", self.on_reset_clicked)
        vbox.pack_start(reset_button, True, True, 0)

        self.timer = None
        self.time_left = 25 * 60

    def on_start_clicked(self, widget):
        if not self.timer:
            self.timer = GLib.timeout_add(1000, self.update_timer)
            self.label.set_text(self.format_time(self.time_left))

    def on_reset_clicked(self, widget):
        if self.timer:
            GLib.source_remove(self.timer)
            self.timer = None
        self.time_left = 25 * 60
        self.label.set_text(self.format_time(self.time_left))

    def update_timer(self):
        self.time_left -= 1
        self.label.set_text(self.format_time(self.time_left))
        if self.time_left <= 0:
            self.time_left = 0
            self.label.set_text("Done!")
            self.timer = None
            return False
        return True

    def format_time(self, seconds):
        minutes = seconds // 60
        seconds = seconds % 60
        return f"{minutes:02}:{seconds:02}"

win = PomodoroApp()
win.connect("destroy", Gtk.main_quit)
win.show_all()
Gtk.main()
