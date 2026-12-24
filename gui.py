import tkinter as tk
import os


class WifiQRApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("WiFi Quick Spread")
        self.root.geometry("800x650")
        self.root.resizable(False, False)
        self.root.configure(bg="white")

        self.qr_image = None
        self._create_widgets()

    def _create_widgets(self):
        # アプリ名（黒枠なし）
        self.title_label = tk.Label(
            self.root,
            text="WiFi Quick Spread",
            font=("", 18, "bold"),
            bg="white",
            fg="black",
            pady=8,
        )
        self.title_label.pack(pady=(25, 20))

        # 入力エリア（SSID・パスワード）
        form_frame = tk.Frame(self.root, bg="white")
        form_frame.pack(pady=5)
        form_frame.grid_columnconfigure(0, minsize=110) 
        form_frame.grid_columnconfigure(2, minsize=110)

        tk.Label(form_frame, text="SSID", font=("", 12), bg="white", fg="black").grid(
            row=0, column=0, sticky="e", padx=(0, 10), pady=6
        )
        self.ssid_entry = tk.Entry(
            form_frame,
            width=28,
            font=("", 12),
            bg="white",
            fg="black",
            insertbackground="black",
            highlightbackground="black",
            highlightcolor="black",
            highlightthickness=1,
            relief="flat",
        )
        self.ssid_entry.grid(row=0, column=1, pady=6)

        #表示/非表示の切り替えチェックボックス
        self.show_password_var = tk.BooleanVar(value=False)
        self.show_password_check = tk.Checkbutton(
            form_frame,
            text="表示",
            variable=self.show_password_var,
            command=self.toggle_password,
            bg="white",
            fg="black",
            activebackground="white",
            font=("", 11),
        )
        self.show_password_check.grid(row=1, column=2, sticky="w", padx=(10, 0), pady=6)

        tk.Label(form_frame, text="パスワード", font=("", 12), bg="white", fg="black").grid(
            row=1, column=0, sticky="e", padx=(0, 10), pady=6
        )
        self.password_entry = tk.Entry(
            form_frame,
            width=28,
            font=("", 12),
            bg="white",
            fg="black",
            insertbackground="black",
            highlightbackground="black",
            highlightcolor="black",
            highlightthickness=1,
            relief="flat",
            show="●",
        )
        self.password_entry.grid(row=1, column=1, pady=6)

        # 作成ボタン
        self.create_button = tk.Button(
            self.root,
            text="作成",
            width=12,
            font=("", 12),
            fg="black",
            highlightbackground="white",
            command=self.on_create_click,
        )
        self.create_button.pack(pady=(15, 5))

        # エラーメッセージ表示用（未入力時などに使用）
        self.message_label = tk.Label(
            self.root, text="", bg="white", fg="red", font=("", 10)
        )
        self.message_label.pack(pady=(0, 10))

        # サンプルQRコード表示
        qr_frame = tk.Frame(
            self.root,
            bg="white",
            relief="solid",
            bd=1,
            padx=8,
            pady=8,
        )
        qr_frame.pack(pady=5)

        self.qr_label = tk.Label(qr_frame, bg="white")
        self.qr_label.pack()

        base_dir = os.path.dirname(os.path.abspath(__file__))
        sample_qr_path = os.path.join(base_dir, "image_qr", "qr_example.png")
        if os.path.exists(sample_qr_path):
            self.qr_image = tk.PhotoImage(file=sample_qr_path)
            self.qr_label.config(image=self.qr_image)

    #パスワードの表示・非表示を切り替える
    def toggle_password(self):
        if self.show_password_var.get():
            self.password_entry.config(show="")
        else:
            self.password_entry.config(show="●")
    
    def on_create_click(self):
        ssid = self.ssid_entry.get()
        password = self.password_entry.get()

        # TODO: 後から module/input_check.py と module/qr_generate.py をここで呼び出す
        print(f"SSID: {ssid}, Password: {password}")
        self.message_label.config(text="")


def run_gui():
    root = tk.Tk()
    WifiQRApp(root)
    root.mainloop()