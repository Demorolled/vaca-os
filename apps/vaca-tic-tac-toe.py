import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk

class TicTacToe(Gtk.Window):
    def __init__(self):
        Gtk.Window.__init__(self, title="Vaca Tic Tac Toe")
        self.set_default_size(300, 340)
        self.set_border_width(10)

        vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        self.add(vbox)

        self.status_label = Gtk.Label(label="X starts")
        vbox.pack_start(self.status_label, False, False, 0)

        grid = Gtk.Grid()
        vbox.pack_start(grid, True, True, 0)

        self.buttons = [[None for _ in range(3)] for _ in range(3)]
        for i in range(3):
            for j in range(3):
                button = Gtk.Button()
                button.set_size_request(80, 80)
                button.connect("clicked", self.on_button_clicked, (i, j))
                grid.attach(button, j, i, 1, 1)
                self.buttons[i][j] = button

        self.current_player = "X"
        self.finished = False

        new_button = Gtk.Button(label="New Game")
        new_button.connect("clicked", self.on_new_game)
        vbox.pack_start(new_button, False, False, 0)

    def on_button_clicked(self, button, pos):
        if self.finished:
            return
        i, j = pos
        if self.buttons[i][j].get_label() is not None:
            return
        self.buttons[i][j].set_label(self.current_player)
        winner = self.check_winner()
        if winner == "full":
            self.status_label.set_text("It's a draw!")
            self.finished = True
        elif winner:
            self.status_label.set_text(f"{self.current_player} wins!")
            self.finished = True
        else:
            self.current_player = "O" if self.current_player == "X" else "X"
            self.status_label.set_text(f"Turn: {self.current_player}")

    def check_winner(self):
        b = self.buttons
        lines = []
        for i in range(3):
            lines.append([b[i][0], b[i][1], b[i][2]])
            lines.append([b[0][i], b[1][i], b[2][i]])
        lines.append([b[0][0], b[1][1], b[2][2]])
        lines.append([b[0][2], b[1][1], b[2][0]])
        for line in lines:
            labels = [x.get_label() for x in line]
            if labels[0] is not None and labels[0] == labels[1] == labels[2]:
                return True
        if all(cell.get_label() is not None for row in b for cell in row):
            return "full"
        return False

    def on_new_game(self, widget):
        for row in self.buttons:
            for button in row:
                button.set_label("")
        self.current_player = "X"
        self.finished = False
        self.status_label.set_text("X starts")

win = TicTacToe()
win.connect("destroy", Gtk.main_quit)
win.show_all()
Gtk.main()
