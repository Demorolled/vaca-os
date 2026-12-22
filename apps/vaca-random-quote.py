import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk
import random

class QuoteApp(Gtk.Window):
    def __init__(self):
        Gtk.Window.__init__(self, title="Vaca Random Quote")
        self.set_border_width(10)
        self.set_default_size(320, 200)

        vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        self.add(vbox)

        self.quotes = [
            "Life is what happens when you're busy making other plans.",
            "Get busy living or get busy dying.",
            "You only live once, but if you do it right, once is enough.",
            "Be the change that you wish to see in the world.",
            "In three words I can sum up everything I've learned about life: it goes on."
        ]
        self.quote = Gtk.Label(label="")
        self.quote.set_line_wrap(True)
        self.quote.set_max_width_chars(36)
        vbox.pack_start(self.quote, True, True, 0)

        button = Gtk.Button(label="New Quote")
        button.connect("clicked", self.on_button_clicked)
        vbox.pack_start(button, False, False, 0)

        self.show_quote()

    def show_quote(self):
        self.quote.set_text(random.choice(self.quotes))

    def on_button_clicked(self, widget):
        self.show_quote()

win = QuoteApp()
win.connect("destroy", Gtk.main_quit)
win.show_all()
Gtk.main()
