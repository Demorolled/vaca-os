import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk

class VacaGCD(Gtk.Window):
    def __init__(self):
        Gtk.Window.__init__(self, title="Vaca GCD")
        self.set_border_width(10)

        vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        self.add(vbox)

        self.label = Gtk.Label(label="Enter two numbers:")
        vbox.pack_start(self.label, True, True, 0)

        self.entry1 = Gtk.Entry()
        vbox.pack_start(self.entry1, True, True, 0)

        self.entry2 = Gtk.Entry()
        vbox.pack_start(self.entry2, True, True, 0)

        self.button = Gtk.Button(label="Calculate GCD")
        self.button.connect("clicked", self.on_calculate_clicked)
        vbox.pack_start(self.button, True, True, 0)

        self.result_label = Gtk.Label(label="")
        vbox.pack_start(self.result_label, True, True, 0)

    def on_calculate_clicked(self, widget):
        try:
            num1 = int(self.entry1.get_text())
            num2 = int(self.entry2.get_text())
            gcd = self.gcd(num1, num2)
            self.result_label.set_text(f"GCD: {gcd}")
        except ValueError:
            self.result_label.set_text("Please enter valid integers.")

    def gcd(self, a, b):
        while b:
            a, b = b, a % b
        return a

win = VacaGCD()
win.connect("destroy", Gtk.main_quit)
win.show_all()
for _w in Gtk.Window.list_toplevels():
    _w.connect("destroy", Gtk.main_quit)
Gtk.main()
