import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk, Gdk

class VacaNotePad(Gtk.Window):
    def __init__(self):
        Gtk.Window.__init__(self, title="Vaca Note Pad")
        self.set_default_size(400, 300)
        self.connect("destroy", Gtk.main_quit)

        vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        self.add(vbox)

        self.textview = Gtk.TextView()
        scrolled_window = Gtk.ScrolledWindow()
        scrolled_window.set_policy(Gtk.PolicyType.AUTOMATIC, Gtk.PolicyType.AUTOMATIC)
        scrolled_window.add(self.textview)
        vbox.pack_start(scrolled_window, True, True, 0)

        save_button = Gtk.Button(label="Save Note")
        save_button.connect("clicked", self.on_save_clicked)
        vbox.pack_start(save_button, False, False, 0)

    def on_save_clicked(self, button):
        dialog = Gtk.FileChooserDialog("Save Note", self,
                                      Gtk.FileChooserAction.SAVE,
                                      (Gtk.STOCK_CANCEL, Gtk.ResponseType.CANCEL,
                                       Gtk.STOCK_SAVE, Gtk.ResponseType.OK))
        dialog.set_default_response(Gtk.ResponseType.OK)
        dialog.set_current_name("note.txt")

        response = dialog.run()
        if response == Gtk.ResponseType.OK:
            filename = dialog.get_filename()
            with open(filename, 'w') as f:
                buffer = self.textview.get_buffer()
                text = buffer.get_text(buffer.get_start_iter(), buffer.get_end_iter(), True)
                f.write(text)
        dialog.destroy()

win = VacaNotePad()
win.show_all()
for _w in Gtk.Window.list_toplevels():
    _w.connect("destroy", Gtk.main_quit)
Gtk.main()
