import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk

class VacaChecklist(Gtk.Window):
    def __init__(self):
        Gtk.Window.__init__(self, title="Vaca Checklist")
        self.set_default_size(300, 200)

        vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        self.add(vbox)

        self.tasks = [
            ("Task 1", False),
            ("Task 2", False),
            ("Task 3", False),
        ]

        for task, completed in self.tasks:
            check = Gtk.CheckButton(label=task)
            check.connect("toggled", self.on_task_toggled, task)
            check.set_active(completed)
            vbox.pack_start(check, True, True, 0)

    def on_task_toggled(self, widget, task):
        for t, c in self.tasks:
            if t == task:
                self.tasks[self.tasks.index((t, c))] = (t, not c)
                break

win = VacaChecklist()
win.connect("destroy", Gtk.main_quit)
win.show_all()
for _w in Gtk.Window.list_toplevels():
    _w.connect("destroy", Gtk.main_quit)
Gtk.main()
