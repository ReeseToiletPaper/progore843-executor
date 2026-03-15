import tkinter as tk
from PIL import Image, ImageTk
import sys
import os

# find exe/script directory
if getattr(sys, "frozen", False):
    BASE_DIR = os.path.dirname(sys.executable)
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

BG_IMAGE = os.path.join(BASE_DIR, "background_good.png")
WINDOW_W = 726
WINDOW_H = 454

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("progore843 executor")
        self.geometry(f"{WINDOW_W}x{WINDOW_H}")
        self.resizable(False, False)

        # SET WINDOW ICON USING BACKGROUND IMAGE
        icon_img = Image.open(BG_IMAGE)
        icon_img = icon_img.resize((64, 64), Image.LANCZOS)
        self.icon = ImageTk.PhotoImage(icon_img)
        self.iconphoto(True, self.icon)

        self.canvas = tk.Canvas(self, width=WINDOW_W, height=WINDOW_H, highlightthickness=0)
        self.canvas.pack()

        img = Image.open(BG_IMAGE)
        img = img.resize((WINDOW_W, WINDOW_H), Image.LANCZOS)
        self.bg = ImageTk.PhotoImage(img)
        self.canvas.create_image(0, 0, anchor="nw", image=self.bg)

        # TEXTBOX
        self.textbox = tk.Text(
            self,
            width=70,
            height=5,
            font=("Consolas", 11),
            relief="solid",
            bd=1
        )
        self.canvas.create_window(363, 315, window=self.textbox)

        # EXECUTE BUTTON
        btn = tk.Button(
            self,
            text="execuot",
            width=18,
            height=2,
            font=("Segoe UI", 10),
            relief="raised",
            bd=1,
            command=self.run_code
        )
        self.canvas.create_window(363, 395, window=btn)

        # SECRET BUTTON (invisible, center of window)
        self.secret_btn = tk.Button(
            self,
            text="",
            width=3,
            height=1,
            relief="flat",
            bd=0,
            bg=self.canvas.cget("bg"),
            activebackground=self.canvas.cget("bg"),
            cursor="arrow",
            command=self.toggle_secret_menu
        )
        self.secret_btn_window = self.canvas.create_window(
            8, 8, window=self.secret_btn
        )

        # Secret menu widgets (hidden by default)
        self.secret_menu_visible = False
        self.atrach_btn = None
        self.script_bub_btn = None
        self.atrach_btn_window = None
        self.script_bub_btn_window = None

    def toggle_secret_menu(self):
        if self.secret_menu_visible:
            # Hide buttons
            if self.atrach_btn_window:
                self.canvas.delete(self.atrach_btn_window)
                self.atrach_btn_window = None
            if self.script_bub_btn_window:
                self.canvas.delete(self.script_bub_btn_window)
                self.script_bub_btn_window = None
            self.atrach_btn = None
            self.script_bub_btn = None
            self.secret_menu_visible = False
        else:
            # Show "atrach" button
            self.atrach_btn = tk.Button(
                self,
                text="atrach",
                width=10,
                height=1,
                font=("Segoe UI", 9),
                relief="raised",
                bd=1,
                command=self.open_atrach
            )
            self.atrach_btn_window = self.canvas.create_window(
                310, 200, window=self.atrach_btn
            )

            # Show "scipt bub" button
            self.script_bub_btn = tk.Button(
                self,
                text="scipt bub",
                width=10,
                height=1,
                font=("Segoe UI", 9),
                relief="raised",
                bd=1,
                command=self.open_script_bub
            )
            self.script_bub_btn_window = self.canvas.create_window(
                420, 200, window=self.script_bub_btn
            )

            self.secret_menu_visible = True

    def open_atrach(self):
        popup = tk.Toplevel(self)
        popup.title("")
        popup.geometry("220x100")
        popup.resizable(False, False)
        popup.grab_set()

        # Center popup over main window
        x = self.winfo_x() + (WINDOW_W // 2) - 110
        y = self.winfo_y() + (WINDOW_H // 2) - 50
        popup.geometry(f"+{x}+{y}")

        lbl = tk.Label(
            popup,
            text="atrached succesfuy",
            font=("Segoe UI", 11),
            pady=15
        )
        lbl.pack()

        ok_btn = tk.Button(
            popup,
            text="ok",
            width=8,
            command=popup.destroy,
            font=("Segoe UI", 10)
        )
        ok_btn.pack()

    def open_script_bub(self):
        # Placeholder — wire this up however you want
        pass

    def run_code(self):
        code = self.textbox.get("1.0", tk.END).strip()
        if code:
            print(code)

if __name__ == "__main__":
    App().mainloop()