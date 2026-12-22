import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk, GLib
import time

class Stopwatch(Gtk.Window):
    def __init__(self):
        super().__init__(title="Vaca Stopwatch")
        self.set_default_size(220, 140)
        self.set_border_width(10)

        vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        self.add(vbox)

        self.label = Gtk.Label(label="00:00.0")
        vbox.pack_start(self.label, True, True, 0)

        buttons = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
        vbox.pack_start(buttons, False, False, 0)

        self.toggle_button = Gtk.Button(label="Start")
        self.toggle_button.connect("clicked", self.on_start_stop)
        buttons.pack_start(self.toggle_button, True, True, 0)

        reset_button = Gtk.Button(label="Reset")
        reset_button.connect("clicked", self.on_reset)
        buttons.pack_start(reset_button, True, True, 0)

        self.running = False
        self.start_time = 0.0
        self.elapsed_time = 0.0
        self.timer_id = None

    def on_start_stop(self, widget):
        if self.running:
            self.running = False
            self.elapsed_time += time.time() - self.start_time
            if self.timer_id:
                GLib.source_remove(self.timer_id)
                self.timer_id = None
            self.toggle_button.set_label("Start")
        else:
            self.running = True
            self.start_time = time.time() - self.elapsed_time
            self.timer_id = GLib.timeout_add(100, self.update_label)
            self.toggle_button.set_label("Stop")
        self.update_label()

    def on_reset(self, widget):
        if self.running:
            self.on_start_stop(None)
        self.elapsed_time = 0.0
        self.update_label()

    def update_label(self):
        total = self.elapsed_time
        if self.running:
            total += time.time() - self.start_time
        minutes, seconds = divmod(int(total), 60)
        tenths = int((total - int(total)) * 10)
        self.label.set_text(f"{minutes:02}:{seconds:02}.{tenths}")
        return True

win = Stopwatch()
win.connect("destroy", Gtk.main_quit)
win.show_all()
Gtk.main()
