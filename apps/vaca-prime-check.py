import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk

def is_prime(num):
    if num <= 1:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

class PrimeCheckWindow(Gtk.Window):
    def __init__(self):
        Gtk.Window.__init__(self, title="Vaca Prime Check")
        self.set_default_size(300, 100)

        vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        self.add(vbox)

        self.entry = Gtk.Entry()
        vbox.pack_start(self.entry, True, True, 0)

        self.label = Gtk.Label(label="Enter a number and press Check")
        vbox.pack_start(self.label, True, True, 0)

        self.button = Gtk.Button(label="Check")
        self.button.connect("clicked", self.on_check_clicked)
        vbox.pack_start(self.button, True, True, 0)

    def on_check_clicked(self, widget):
        try:
            number = int(self.entry.get_text())
            result = "Prime" if is_prime(number) else "Not Prime"
            self.label.set_text(f"Number {number} is {result}")
        except ValueError:
            self.label.set_text("Please enter a valid integer")

win = PrimeCheckWindow()
win.connect("destroy", Gtk.main_quit)
win.show_all()
for _w in Gtk.Window.list_toplevels():
    _w.connect("destroy", Gtk.main_quit)
Gtk.main()
