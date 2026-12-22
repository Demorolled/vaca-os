import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk, Gdk

class PalindromeApp(Gtk.Window):
    def __init__(self):
        Gtk.Window.__init__(self, title="Vaca Palindrome")
        self.set_default_size(300, 100)
        
        vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        self.add(vbox)
        
        self.entry = Gtk.Entry()
        vbox.pack_start(self.entry, True, True, 0)
        
        self.label = Gtk.Label(label="")
        vbox.pack_start(self.label, True, True, 0)
        
        self.entry.connect("activate", self.on_entry_activate)
    
    def on_entry_activate(self, widget):
        word = widget.get_text().lower()
        if word == word[::-1]:
            self.label.set_text("It's a palindrome!")
        else:
            self.label.set_text("Not a palindrome.")

win = PalindromeApp()
win.connect("destroy", Gtk.main_quit)
win.show_all()
for _w in Gtk.Window.list_toplevels():
    _w.connect("destroy", Gtk.main_quit)
Gtk.main()
