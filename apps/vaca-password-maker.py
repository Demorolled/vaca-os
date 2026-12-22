import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk, Gdk

class PasswordMaker(Gtk.Window):
    def __init__(self):
        Gtk.Window.__init__(self, title="Vaca Password Maker")
        self.set_default_size(400, 100)
        self.connect("destroy", Gtk.main_quit)

        vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        self.add(vbox)

        label = Gtk.Label(label="Your new password:")
        vbox.pack_start(label, True, True, 0)

        self.password_entry = Gtk.Entry()
        self.password_entry.set_visibility(False)
        vbox.pack_start(self.password_entry, True, True, 0)

        button = Gtk.Button(label="Generate Password")
        button.connect("clicked", self.on_generate_clicked)
        vbox.pack_start(button, True, True, 0)

    def on_generate_clicked(self, widget):
        import random
        import string
        password = ''.join(random.choices(string.ascii_letters + string.digits, k=16))
        self.password_entry.set_text(password)

win = PasswordMaker()
win.show_all()
for _w in Gtk.Window.list_toplevels():
    _w.connect("destroy", Gtk.main_quit)
Gtk.main()
