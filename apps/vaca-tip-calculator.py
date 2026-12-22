import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk

class TipCalculator(Gtk.Window):
    def __init__(self):
        Gtk.Window.__init__(self, title="Vaca Tip Calculator")
        self.set_default_size(300, 200)
        self.set_border_width(10)

        vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        self.add(vbox)

        vbox.pack_start(Gtk.Label(label="Bill Amount:", xalign=0), False, False, 0)
        self.amount_entry = Gtk.Entry()
        vbox.pack_start(self.amount_entry, False, False, 0)

        vbox.pack_start(Gtk.Label(label="Tip Percentage:", xalign=0), False, False, 0)
        self.percentage_entry = Gtk.Entry()
        vbox.pack_start(self.percentage_entry, False, False, 0)

        calculate_button = Gtk.Button(label="Calculate")
        calculate_button.connect("clicked", self.on_calculate_clicked)
        vbox.pack_start(calculate_button, False, False, 0)

        self.tip_label = Gtk.Label(label="", xalign=0)
        vbox.pack_start(self.tip_label, False, False, 0)

        self.total_label = Gtk.Label(label="", xalign=0)
        vbox.pack_start(self.total_label, False, False, 0)

    def on_calculate_clicked(self, button):
        try:
            amount = float(self.amount_entry.get_text())
            percentage = float(self.percentage_entry.get_text())
            tip = amount * (percentage / 100)
            total = amount + tip
            self.tip_label.set_text(f"Tip: ${tip:.2f}")
            self.total_label.set_text(f"Total: ${total:.2f}")
        except ValueError:
            self.tip_label.set_text("Invalid input")
            self.total_label.set_text("")

win = TipCalculator()
win.connect("destroy", Gtk.main_quit)
win.show_all()
Gtk.main()
