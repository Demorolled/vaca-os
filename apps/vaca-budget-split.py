import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk

class BudgetSplitApp(Gtk.Window):
    def __init__(self):
        Gtk.Window.__init__(self, title="Vaca Budget Split")
        self.set_border_width(10)
        self.set_default_size(260, 220)

        vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        self.add(vbox)

        vbox.pack_start(Gtk.Label(label="Total Amount:", xalign=0), False, False, 0)
        self.amount_entry = Gtk.Entry()
        vbox.pack_start(self.amount_entry, False, False, 0)

        vbox.pack_start(Gtk.Label(label="Number of People:", xalign=0), False, False, 0)
        self.people_entry = Gtk.Entry()
        vbox.pack_start(self.people_entry, False, False, 0)

        split_button = Gtk.Button(label="Split Bill")
        split_button.connect("clicked", self.on_split_clicked)
        vbox.pack_start(split_button, False, False, 0)

        self.result_label = Gtk.Label(label="", xalign=0)
        vbox.pack_start(self.result_label, False, False, 0)

    def on_split_clicked(self, widget):
        try:
            amount = float(self.amount_entry.get_text())
            people = int(self.people_entry.get_text())
            if people <= 0:
                self.result_label.set_text("Number of people must be 1 or more.")
                return
            split_amount = amount / people
            self.result_label.set_text(f"Each person pays: ${split_amount:.2f}")
        except ValueError:
            self.result_label.set_text("Invalid input. Enter numbers only.")

win = BudgetSplitApp()
win.connect("destroy", Gtk.main_quit)
win.show_all()
Gtk.main()
