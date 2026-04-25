import tkinter as tk
import random

CELL = 20
COLS = 30
ROWS = 20
SPEED_MS = 100


class SnakeGame:
    def __init__(self, root):
        self.root = root
        root.title("Snake")
        root.resizable(False, False)
        root.configure(bg="#222")

        self.canvas = tk.Canvas(
            root,
            width=COLS * CELL,
            height=ROWS * CELL,
            bg="#111",
            highlightthickness=0,
        )
        self.canvas.pack()

        self.status = tk.Label(
            root, text="", font=("Arial", 12), bg="#222", fg="#fff", pady=4
        )
        self.status.pack(fill=tk.X)

        root.bind("<Up>", lambda e: self.set_dir(0, -1))
        root.bind("<Down>", lambda e: self.set_dir(0, 1))
        root.bind("<Left>", lambda e: self.set_dir(-1, 0))
        root.bind("<Right>", lambda e: self.set_dir(1, 0))
        root.bind("<space>", lambda e: self.restart())

        self.reset()
        self.tick()

    def reset(self):
        cx, cy = COLS // 2, ROWS // 2
        self.snake = [(cx - 2, cy), (cx - 1, cy), (cx, cy)]
        self.dir = (1, 0)
        self.pending_dir = (1, 0)
        self.score = 0
        self.game_over = False
        self.spawn_food()

    def restart(self):
        if self.game_over:
            self.reset()

    def set_dir(self, dx, dy):
        if self.game_over:
            return
        cx, cy = self.dir
        if (dx, dy) == (-cx, -cy):
            return
        self.pending_dir = (dx, dy)

    def spawn_food(self):
        free = [
            (x, y)
            for x in range(COLS)
            for y in range(ROWS)
            if (x, y) not in self.snake
        ]
        if not free:
            self.game_over = True
            return
        self.food = random.choice(free)

    def tick(self):
        if not self.game_over:
            self.dir = self.pending_dir
            hx, hy = self.snake[-1]
            new_head = (hx + self.dir[0], hy + self.dir[1])

            if (
                new_head[0] < 0
                or new_head[0] >= COLS
                or new_head[1] < 0
                or new_head[1] >= ROWS
                or new_head in self.snake
            ):
                self.game_over = True
            else:
                self.snake.append(new_head)
                if new_head == self.food:
                    self.score += 1
                    self.spawn_food()
                else:
                    self.snake.pop(0)

        self.draw()
        self.root.after(SPEED_MS, self.tick)

    def draw(self):
        self.canvas.delete("all")

        fx, fy = self.food
        self.canvas.create_oval(
            fx * CELL + 2,
            fy * CELL + 2,
            (fx + 1) * CELL - 2,
            (fy + 1) * CELL - 2,
            fill="#e74c3c",
            outline="",
        )

        for i, (x, y) in enumerate(self.snake):
            color = "#2ecc71" if i == len(self.snake) - 1 else "#27ae60"
            self.canvas.create_rectangle(
                x * CELL + 1,
                y * CELL + 1,
                (x + 1) * CELL - 1,
                (y + 1) * CELL - 1,
                fill=color,
                outline="",
            )

        if self.game_over:
            self.canvas.create_text(
                COLS * CELL // 2,
                ROWS * CELL // 2,
                text="GAME OVER\nPress SPACE to restart",
                fill="#fff",
                font=("Arial", 18, "bold"),
                justify="center",
            )

        self.status.config(text=f"Score: {self.score}    (Arrow keys to move)")


def main():
    root = tk.Tk()
    SnakeGame(root)
    root.mainloop()


if __name__ == "__main__":
    main()
