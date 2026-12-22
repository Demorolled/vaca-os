import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk, GdkPixbuf

class VacaBMICalculator(Gtk.Window):
    def __init__(self):
        Gtk.Window.__init__(self, title="Vaca BMI")
        self.set_default_size(300, 200)
        self.connect("destroy", Gtk.main_quit)

        vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        self.add(vbox)

        label = Gtk.Label(label="Calculate your BMI")
        vbox.pack_start(label, True, True, 0)

        self.weight_entry = Gtk.Entry()
        self.weight_entry.set_placeholder_text("Weight (kg)")
        vbox.pack_start(self.weight_entry, True, True, 0)

        self.height_entry = Gtk.Entry()
        self.height_entry.set_placeholder_text("Height (cm)")
        vbox.pack_start(self.height_entry, True, True, 0)

        self.calculate_button = Gtk.Button(label="Calculate")
        self.calculate_button.connect("clicked", self.on_calculate_clicked)
        vbox.pack_start(self.calculate_button, True, True, 0)

        self.result_label = Gtk.Label(label="")
        vbox.pack_start(self.result_label, True, True, 0)

    def on_calculate_clicked(self, button):
        try:
            weight = float(self.weight_entry.get_text())
            height = float(self.height_entry.get_text())
            bmi = weight / ((height / 100) ** 2)
            self.result_label.set_text(f"BMI: {bmi:.2f}")
        except ValueError:
            self.result_label.set_text("Invalid input")

win = VacaBMICalculator()
win.show_all()
for _w in Gtk.Window.list_toplevels():
    _w.connect("destroy", Gtk.main_quit)
Gtk.main()
