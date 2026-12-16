
import tkinter as tk
from tkinter import ttk, messagebox
import threading

from modules.strength_checker import analyze_password
from modules.password_generator import generate_password
from modules.entropy_calculator import calculate_entropy
from modules.breach_checker import check_password_breach


BG = "#101827"
CARD = "#1e293b"
BLUE = "#38bdf8"
WHITE = "#ffffff"
GREEN = "#22c55e"
RED = "#ef4444"
YELLOW = "#facc15"


def main():

    root = tk.Tk()
    root.title("Password Security Toolkit")
    root.geometry("950x720")
    root.minsize(750, 600)
    root.configure(bg=BG)

    # HEADER

    tk.Label(
        root,
        text="PASSWORD SECURITY TOOLKIT",
        font=("Arial", 24, "bold"),
        bg=BG,
        fg=WHITE
    ).pack(pady=(25, 5))

    tk.Label(
        root,
        text="Analyze | Generate | Protect",
        font=("Arial", 12),
        bg=BG,
        fg=BLUE
    ).pack(pady=(0, 20))

    # STYLES

    style = ttk.Style()
    style.theme_use("clam")

    style.configure(
        "TNotebook",
        background=BG,
        borderwidth=0
    )

    style.configure(
        "TNotebook.Tab",
        background=CARD,
        foreground=WHITE,
        padding=[22, 12]
    )

    style.map(
        "TNotebook.Tab",
        background=[("selected", BLUE)],
        foreground=[("selected", BG)]
    )

    style.configure(
        "Blue.Horizontal.TProgressbar",
        troughcolor=CARD,
        background=BLUE
    )

    notebook = ttk.Notebook(root)
    notebook.pack(
        fill="both",
        expand=True,
        padx=25,
        pady=15
    )

    # ==========================
    # ANALYZE PASSWORD TAB
    # ==========================

    analyze_tab = tk.Frame(
        notebook,
        bg=BG
    )

    notebook.add(
        analyze_tab,
        text="Analyze Password"
    )

    tk.Label(
        analyze_tab,
        text="Password Security Analysis",
        font=("Arial", 18, "bold"),
        bg=BG,
        fg=WHITE
    ).pack(pady=(25, 15))

    password_var = tk.StringVar()

    password_entry = tk.Entry(
        analyze_tab,
        textvariable=password_var,
        font=("Arial", 14),
        width=35,
        show="*",
        justify="center"
    )

    password_entry.pack(pady=8)

    show_var = tk.BooleanVar(value=False)

    def toggle_password():

        password_entry.config(
            show="" if show_var.get() else "*"
        )

    tk.Checkbutton(
        analyze_tab,
        text="Show Password",
        variable=show_var,
        command=toggle_password,
        bg=BG,
        fg=WHITE,
        selectcolor=CARD,
        activebackground=BG,
        activeforeground=WHITE
    ).pack()

    # STRENGTH METER

    strength_status = tk.Label(
        analyze_tab,
        text="Strength: Not checked",
        font=("Arial", 13, "bold"),
        bg=BG,
        fg=WHITE
    )

    strength_status.pack(pady=(20, 5))

    strength_meter = ttk.Progressbar(
        analyze_tab,
        orient="horizontal",
        length=350,
        mode="determinate",
        maximum=5,
        style="Blue.Horizontal.TProgressbar"
    )

    strength_meter.pack(pady=8)

    result_label = tk.Label(
        analyze_tab,
        text="Analysis results will appear here",
        font=("Arial", 11),
        bg=BG,
        fg=BLUE,
        justify="left"
    )

    result_label.pack(pady=15)

    def analyze():

        password = password_var.get()

        if not password:
            messagebox.showwarning(
                "Input Required",
                "Please enter a password."
            )
            return

        score, strength, feedback = analyze_password(password)

        entropy = calculate_entropy(password)

        strength_meter["value"] = score

        if strength == "Weak":
            strength_status.config(
                text="Strength: Weak",
                fg=RED
            )

        elif strength == "Medium":
            strength_status.config(
                text="Strength: Medium",
                fg=YELLOW
            )

        else:
            strength_status.config(
                text="Strength: Strong",
                fg=GREEN
            )

        style.configure(
            "Blue.Horizontal.TProgressbar",
            background=(
                RED if strength == "Weak"
                else YELLOW if strength == "Medium"
                else GREEN
            )
        )

        result = (
            f"Security Score: {score}/5\n"
            f"Password Strength: {strength}\n"
            f"Entropy: {entropy} bits\n\n"
        )

        if feedback:

            result += "Suggestions:\n"

            result += "\n".join(
                "- " + item for item in feedback
            )

        else:

            result += "All strength checks passed!"

        result_label.config(
            text=result,
            fg=BLUE
        )

    # BREACH CHECK

    def breach_worker(password):

        try:

            result = check_password_breach(password)

            if result["breached"]:

                text = (
                    "This password was found in known breaches.\n\n"
                    f"Exposure count: {result['exposure_count']}"
                )

                root.after(
                    0,
                    lambda: messagebox.showwarning(
                        "Password Breached",
                        text
                    )
                )

            else:

                root.after(
                    0,
                    lambda: messagebox.showinfo(
                        "Breach Check",
                        "No match found in the checked breach database."
                    )
                )

        except (ConnectionError, ValueError) as error:

            root.after(
                0,
                lambda: messagebox.showerror(
                    "Breach Check Error",
                    str(error)
                )
            )

        finally:

            root.after(
                0,
                lambda: breach_button.config(
                    state="normal",
                    text="Check Data Breach"
                )
            )

    def check_breach():

        password = password_var.get()

        if not password:

            messagebox.showwarning(
                "Input Required",
                "Please enter a password."
            )

            return

        breach_button.config(
            state="disabled",
            text="Checking..."
        )

        thread = threading.Thread(
            target=breach_worker,
            args=(password,),
            daemon=True
        )

        thread.start()

    button_frame = tk.Frame(
        analyze_tab,
        bg=BG
    )

    button_frame.pack(pady=12)

    tk.Button(
        button_frame,
        text="Analyze Password",
        command=analyze,
        bg=BLUE,
        fg=BG,
        font=("Arial", 11, "bold"),
        padx=18,
        pady=9
    ).pack(side="left", padx=8)

    breach_button = tk.Button(
        button_frame,
        text="Check Data Breach",
        command=check_breach,
        bg="#f97316",
        fg=WHITE,
        font=("Arial", 11, "bold"),
        padx=18,
        pady=9
    )

    breach_button.pack(side="left", padx=8)

    # ==========================
    # PASSWORD GENERATOR TAB
    # ==========================

    generator_tab = tk.Frame(
        notebook,
        bg=BG
    )

    notebook.add(
        generator_tab,
        text="Password Generator"
    )

    tk.Label(
        generator_tab,
        text="Secure Password Generator",
        font=("Arial", 19, "bold"),
        bg=BG,
        fg=WHITE
    ).pack(pady=25)

    length_var = tk.IntVar(value=16)

    tk.Label(
        generator_tab,
        text="Password Length",
        font=("Arial", 12),
        bg=BG,
        fg=WHITE
    ).pack()

    tk.Spinbox(
        generator_tab,
        from_=8,
        to=64,
        textvariable=length_var,
        width=10,
        font=("Arial", 12)
    ).pack(pady=12)

    lower_var = tk.BooleanVar(value=True)
    upper_var = tk.BooleanVar(value=True)
    digits_var = tk.BooleanVar(value=True)
    symbols_var = tk.BooleanVar(value=True)

    options = [
        ("Lowercase Letters", lower_var),
        ("Uppercase Letters", upper_var),
        ("Numbers", digits_var),
        ("Special Characters", symbols_var)
    ]

    for label, variable in options:

        tk.Checkbutton(
            generator_tab,
            text=label,
            variable=variable,
            bg=BG,
            fg=WHITE,
            selectcolor=CARD,
            activebackground=BG,
            activeforeground=WHITE,
            font=("Arial", 11)
        ).pack(pady=4)

    generated_var = tk.StringVar()

    generated_entry = tk.Entry(
        generator_tab,
        textvariable=generated_var,
        font=("Arial", 14),
        width=35,
        justify="center"
    )

    generated_entry.pack(pady=22)

    def generate():

        try:

            password = generate_password(
                length=length_var.get(),
                use_lowercase=lower_var.get(),
                use_uppercase=upper_var.get(),
                use_digits=digits_var.get(),
                use_symbols=symbols_var.get()
            )

            generated_var.set(password)

        except (ValueError, tk.TclError) as error:

            messagebox.showerror(
                "Generation Error",
                str(error)
            )

    def copy_password():

        password = generated_var.get()

        if not password:

            messagebox.showwarning(
                "No Password",
                "Generate a password first."
            )

            return

        root.clipboard_clear()
        root.clipboard_append(password)

        messagebox.showinfo(
            "Copied",
            "Password copied to clipboard."
        )

    tk.Button(
        generator_tab,
        text="Generate Password",
        command=generate,
        bg=BLUE,
        fg=BG,
        font=("Arial", 12, "bold"),
        padx=22,
        pady=9
    ).pack(pady=7)

    tk.Button(
        generator_tab,
        text="Copy Password",
        command=copy_password,
        bg=GREEN,
        fg=BG,
        font=("Arial", 11, "bold"),
        padx=22,
        pady=9
    ).pack(pady=7)

    # FOOTER

    tk.Label(
        root,
        text="Password Security Toolkit | Python Project",
        font=("Arial", 9),
        bg=BG,
        fg="#94a3b8"
    ).pack(pady=10)

    root.mainloop()


if __name__ == "__main__":
    main()
