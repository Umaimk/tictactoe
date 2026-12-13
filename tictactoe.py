"""Tic-Tac-Toe vs an unbeatable minimax AI (Python + Tkinter, no extra installs)."""
import random
import tkinter as tk

LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]
HUMAN, AI = "X", "O"


def winner(b):
    """Return (player, line) if the game is over, else None. Player is 'D' for a draw."""
    for a, c, d in LINES:
        if b[a] and b[a] == b[c] == b[d]:
            return b[a], (a, c, d)
    return ("D", ()) if None not in b else None


def minimax(b, is_ai, depth, alpha, beta):
    """Minimax with alpha-beta pruning. Positive score = good for the AI."""
    r = winner(b)
    if r:
        p = r[0]
        return 10 - depth if p == AI else depth - 10 if p == HUMAN else 0
    best = float("-inf") if is_ai else float("inf")
    for i in range(9):
        if b[i] is None:
            b[i] = AI if is_ai else HUMAN
            s = minimax(b, not is_ai, depth + 1, alpha, beta)
            b[i] = None
            if is_ai:
                best, alpha = max(best, s), max(alpha, s)
            else:
                best, beta = min(best, s), min(beta, s)
            if beta <= alpha:
                break
    return best


def best_move(b):
    scores = {}
    for i in range(9):
        if b[i] is None:
            b[i] = AI
            scores[i] = minimax(b, False, 1, float("-inf"), float("inf"))
            b[i] = None
    return max(scores, key=scores.get)


class Game:
    def __init__(self, root):
        self.root = root
        root.title("Tic-Tac-Toe vs AI")
        root.configure(bg="#0f172a")
        self.score = {"X": 0, "O": 0, "D": 0}
        self.difficulty = tk.StringVar(value="Hard")
        self.ai_first = tk.BooleanVar(value=False)

        self.score_lbl = tk.Label(root, bg="#0f172a", fg="#e2e8f0", font=("Arial", 11))
        self.score_lbl.grid(row=0, column=0, columnspan=3, pady=8)

        self.btns = []
        for i in range(9):
            b = tk.Button(root, text="", width=4, height=2, font=("Arial", 28, "bold"),
                          bg="#1e293b", fg="#e2e8f0", relief="flat",
                          command=lambda i=i: self.human_move(i))
            b.grid(row=1 + i // 3, column=i % 3, padx=4, pady=4)
            self.btns.append(b)

        self.status = tk.Label(root, bg="#0f172a", fg="#e2e8f0", font=("Arial", 12, "bold"))
        self.status.grid(row=4, column=0, columnspan=3, pady=6)

        bar = tk.Frame(root, bg="#0f172a")
        bar.grid(row=5, column=0, columnspan=3, pady=8)
        tk.OptionMenu(bar, self.difficulty, "Easy", "Medium", "Hard").pack(side="left", padx=4)
        tk.Checkbutton(bar, text="AI first", variable=self.ai_first, bg="#0f172a",
                       fg="#e2e8f0", selectcolor="#1e293b").pack(side="left", padx=4)
        tk.Button(bar, text="New game", command=self.new_game).pack(side="left", padx=4)
        self.new_game()

    def new_game(self):
        self.board = [None] * 9
        self.over = False
        for b in self.btns:
            b.config(text="", bg="#1e293b", state="normal")
        self.update_score()
        if self.ai_first.get():
            self.status.config(text="AI is thinking...")
            self.root.after(350, self.ai_move)
        else:
            self.status.config(text="Your turn (X)")

    def update_score(self):
        s = self.score
        self.score_lbl.config(text=f"You (X): {s['X']}   Draws: {s['D']}   AI (O): {s['O']}")

    def place(self, i, player):
        self.board[i] = player
        self.btns[i].config(text=player, fg="#38bdf8" if player == HUMAN else "#f472b6",
                            state="disabled", disabledforeground="#38bdf8" if player == HUMAN else "#f472b6")

    def check_end(self):
        r = winner(self.board)
        if not r:
            return False
        p, line = r
        self.over = True
        self.score[p] += 1
        for i in line:
            self.btns[i].config(bg="#22c55e")
        for b in self.btns:
            b.config(state="disabled")
        self.status.config(text="It's a draw!" if p == "D" else "You win!" if p == HUMAN else "AI wins!")
        self.update_score()
        return True

    def human_move(self, i):
        if self.over or self.board[i]:
            return
        self.place(i, HUMAN)
        if self.check_end():
            return
        self.status.config(text="AI is thinking...")
        self.root.after(350, self.ai_move)

    def ai_move(self):
        free = [i for i in range(9) if self.board[i] is None]
        d = self.difficulty.get()
        smart = d == "Hard" or (d == "Medium" and random.random() < 0.5)
        self.place(best_move(self.board) if smart else random.choice(free), AI)
        if not self.check_end():
            self.status.config(text="Your turn (X)")


if __name__ == "__main__":
    root = tk.Tk()
    Game(root)
    root.mainloop()
