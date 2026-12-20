
import sys
import subprocess
from pathlib import Path
import tkinter as tk
from tkinter import messagebox


def get_script_path():
    """Locate checker.ps1 in development or packaged EXE mode."""
    if getattr(sys, "frozen", False):
        base_path = Path(sys._MEIPASS)
    else:
        base_path = Path(__file__).resolve().parent

    return base_path / "checker.ps1"


def main():
    root = tk.Tk()
    root.withdraw()

    accepted = messagebox.askyesno(
        "Software Update",
        "A software update is available.\n\n"
        "Would you like to install it now?"
    )

    if not accepted:
        root.destroy()
        return

    script_path = get_script_path()

    if not script_path.is_file():
        messagebox.showerror(
            "Update Error",
            "The update script could not be found."
        )
        root.destroy()
        return

    try:
        subprocess.Popen(
            [
                "powershell.exe",
                "-NoProfile",
                "-File",
                str(script_path)
            ],
            creationflags=subprocess.CREATE_NEW_CONSOLE
        )

        messagebox.showinfo(
            "Software Update",
            "The update process has started."
        )

    except OSError as error:
        messagebox.showerror(
            "Update Error",
            f"Unable to start the update:\n{error}"
        )

    root.destroy()


if __name__ == "__main__":
    main()
