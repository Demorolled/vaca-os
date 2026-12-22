import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk

class VacaQuiz(Gtk.Window):
    def __init__(self):
        Gtk.Window.__init__(self, title="Vaca Quiz")
        self.set_border_width(10)
        self.set_default_size(340, 190)

        self.questions = [
            ("What is the capital of Peru?", "lima"),
            ("Who wrote 'To Kill a Mockingbird'?", "harper lee"),
            ("What is the chemical symbol for water?", "h2o"),
        ]
        self.index = 0
        self.score = 0

        vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        self.add(vbox)

        self.question_label = Gtk.Label(label="")
        self.question_label.set_line_wrap(True)
        vbox.pack_start(self.question_label, True, True, 0)

        self.entry = Gtk.Entry()
        self.entry.connect("activate", self.on_submit)
        vbox.pack_start(self.entry, False, False, 0)

        self.feedback_label = Gtk.Label(label="")
        vbox.pack_start(self.feedback_label, False, False, 0)

        self.button = Gtk.Button(label="Submit")
        self.button.connect("clicked", self.on_submit)
        vbox.pack_start(self.button, False, False, 0)

        self.show_question()

    def show_question(self):
        self.question_label.set_text(self.questions[self.index][0])

    def on_submit(self, widget):
        if self.index >= len(self.questions):
            return
        answer = self.entry.get_text().strip().lower()
        correct = self.questions[self.index][1].lower()
        if answer == correct:
            self.score += 1
            self.feedback_label.set_text("Correct!")
        else:
            self.feedback_label.set_text(f"Wrong. The answer is: {self.questions[self.index][1]}.")
        self.entry.set_text("")
        self.index += 1
        if self.index < len(self.questions):
            self.show_question()
        else:
            self.question_label.set_text(f"Quiz finished. Your score is {self.score}/{len(self.questions)}")
            self.entry.set_sensitive(False)
            self.button.set_sensitive(False)

win = VacaQuiz()
win.connect("destroy", Gtk.main_quit)
win.show_all()
Gtk.main()
