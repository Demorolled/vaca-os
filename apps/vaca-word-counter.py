import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk, Gdk

class WordCounter(Gtk.Window):
    def __init__(self):
        Gtk.Window.__init__(self, title="Vaca Word Counter")
        self.set_default_size(400, 200)

        vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        self.add(vbox)

        self.textview = Gtk.TextView()
        vbox.pack_start(self.textview, True, True, 0)

        hbox = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
        vbox.pack_start(hbox, False, False, 0)

        self.word_label = Gtk.Label(label="Words: 0")
        hbox.pack_start(self.word_label, True, True, 0)

        self.char_label = Gtk.Label(label="Chars: 0")
        hbox.pack_start(self.char_label, True, True, 0)

        self.textview.connect("key-release-event", self.on_key_release)

    def on_key_release(self, widget, event):
        text = widget.get_buffer().get_text(widget.get_buffer().get_start_iter(), widget.get_buffer().get_end_iter(), False)
        words = text.split()
        self.word_label.set_text(f"Words: {len(words)}")
        self.char_label.set_text(f"Chars: {len(text)}")

win = WordCounter()
win.connect("destroy", Gtk.main_quit)
win.show_all()
for _w in Gtk.Window.list_toplevels():
    _w.connect("destroy", Gtk.main_quit)
Gtk.main()
