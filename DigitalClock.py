"""Modern digital clock desktop application built with Tkinter."""

from __future__ import annotations

import time
import tkinter as tk
from pathlib import Path
from tkinter import font as tkfont
from tkinter import messagebox


class DigitalClockApp:
    """Professional digital clock with theme and time-format controls."""

    WINDOW_WIDTH = 500
    WINDOW_HEIGHT = 250

    THEMES = {
        "dark": {
            "background": "#07111F",
            "surface": "#102033",
            "primary_text": "#E8F6FF",
            "secondary_text": "#8CC9E9",
            "accent": "#3FE0D0",
            "button_background": "#18324A",
            "button_foreground": "#E8F6FF",
        },
        "light": {
            "background": "#F2F7FB",
            "surface": "#DCEAF5",
            "primary_text": "#0F2740",
            "secondary_text": "#496985",
            "accent": "#0DA4B5",
            "button_background": "#C7DCEC",
            "button_foreground": "#102033",
        },
    }

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Digital Clock")
        self.root.resizable(False, False)
        self.root.configure(bg=self.THEMES["dark"]["background"])
        self.root.protocol("WM_DELETE_WINDOW", self._on_close)

        self.current_theme = "dark"
        self.is_24_hour = False
        self.blink_visible = True
        self.update_job: str | None = None
        self.error_dialog_open = False

        self.title_font = self._build_font(("Segoe UI Semibold", 18))
        self.greeting_font = self._build_font(("Segoe UI", 12))
        self.time_font = self._choose_time_font()
        self.date_font = self._build_font(("Segoe UI", 12))
        self.button_font = self._build_font(("Segoe UI Semibold", 10))

        self.time_text = tk.StringVar()
        self.date_text = tk.StringVar()
        self.greeting_text = tk.StringVar()

        self._build_layout()
        self._apply_theme()
        self._center_window()
        self._set_window_icon()
        self.update_time()

    def _build_font(self, fallback: tuple[str, int], weight: str = "normal") -> tkfont.Font:
        """Create a font object from a preferred fallback definition."""
        family, size = fallback
        return tkfont.Font(family=family, size=size, weight=weight)

    def _choose_time_font(self) -> tkfont.Font:
        """Select a digital-looking font if the system provides one."""
        available_fonts = {name.lower() for name in tkfont.families(self.root)}
        digital_candidates = [
            "DS-Digital",
            "Digital-7",
            "Orbitron",
            "Consolas",
            "Courier New",
        ]

        for candidate in digital_candidates:
            if candidate.lower() in available_fonts:
                return tkfont.Font(family=candidate, size=38, weight="bold")

        return tkfont.Font(family="TkFixedFont", size=34, weight="bold")

    def _build_layout(self) -> None:
        """Create and place the UI widgets."""
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=1)

        self.container = tk.Frame(self.root, bd=0, highlightthickness=0)
        self.container.grid(row=0, column=0, padx=24, pady=24, sticky="nsew")
        self.container.grid_columnconfigure(0, weight=1)

        self.title_label = tk.Label(
            self.container,
            text="Digital Clock",
            font=self.title_font,
        )
        self.title_label.grid(row=0, column=0, pady=(0, 8), sticky="n")

        self.greeting_label = tk.Label(
            self.container,
            textvariable=self.greeting_text,
            font=self.greeting_font,
        )
        self.greeting_label.grid(row=1, column=0, pady=(0, 12), sticky="n")

        self.time_label = tk.Label(
            self.container,
            textvariable=self.time_text,
            font=self.time_font,
        )
        self.time_label.grid(row=2, column=0, pady=(0, 10), sticky="n")

        self.date_label = tk.Label(
            self.container,
            textvariable=self.date_text,
            font=self.date_font,
        )
        self.date_label.grid(row=3, column=0, pady=(0, 20), sticky="n")

        self.button_frame = tk.Frame(self.container, bd=0, highlightthickness=0)
        self.button_frame.grid(row=4, column=0, sticky="n")

        self.theme_button = tk.Button(
            self.button_frame,
            text="Switch to Light Theme",
            font=self.button_font,
            command=self.toggle_theme,
            relief="flat",
            padx=16,
            pady=8,
            cursor="hand2",
        )
        self.theme_button.grid(row=0, column=0, padx=6)

        self.format_button = tk.Button(
            self.button_frame,
            text="Use 24-Hour Format",
            font=self.button_font,
            command=self.toggle_time_format,
            relief="flat",
            padx=16,
            pady=8,
            cursor="hand2",
        )
        self.format_button.grid(row=0, column=1, padx=6)

    def _center_window(self) -> None:
        """Place the fixed-size window in the center of the screen."""
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x_position = (screen_width - self.WINDOW_WIDTH) // 2
        y_position = (screen_height - self.WINDOW_HEIGHT) // 2
        self.root.geometry(
            f"{self.WINDOW_WIDTH}x{self.WINDOW_HEIGHT}+{x_position}+{y_position}"
        )

    def _apply_theme(self) -> None:
        """Refresh widget colors to match the active theme."""
        theme = self.THEMES[self.current_theme]

        self.root.configure(bg=theme["background"])
        self.container.configure(bg=theme["surface"])
        self.button_frame.configure(bg=theme["surface"])

        self.title_label.configure(
            bg=theme["surface"],
            fg=theme["primary_text"],
        )
        self.greeting_label.configure(
            bg=theme["surface"],
            fg=theme["secondary_text"],
        )
        self.time_label.configure(
            bg=theme["surface"],
            fg=theme["accent"],
        )
        self.date_label.configure(
            bg=theme["surface"],
            fg=theme["secondary_text"],
        )

        button_settings = {
            "bg": theme["button_background"],
            "fg": theme["button_foreground"],
            "activebackground": theme["accent"],
            "activeforeground": theme["background"],
            "highlightthickness": 0,
            "bd": 0,
        }
        self.theme_button.configure(**button_settings)
        self.format_button.configure(**button_settings)

        self.theme_button.configure(
            text="Switch to Light Theme"
            if self.current_theme == "dark"
            else "Switch to Dark Theme"
        )
        self.format_button.configure(
            text="Use 12-Hour Format" if self.is_24_hour else "Use 24-Hour Format"
        )

    def _set_window_icon(self) -> None:
        """Use a local icon file when one is available."""
        try:
            project_dir = Path(__file__).resolve().parent
            png_icon = project_dir / "clock_icon.png"
            ico_icon = project_dir / "clock_icon.ico"

            if png_icon.exists():
                self.icon_image = tk.PhotoImage(file=str(png_icon))
                self.root.iconphoto(False, self.icon_image)
            elif ico_icon.exists():
                self.root.iconbitmap(str(ico_icon))
        except (tk.TclError, OSError):
            # Custom icon files are optional, so icon support should never stop the app.
            pass

    def toggle_theme(self) -> None:
        """Switch between dark and light appearance."""
        self.current_theme = "light" if self.current_theme == "dark" else "dark"
        self._apply_theme()

    def toggle_time_format(self) -> None:
        """Switch between 12-hour and 24-hour formats."""
        self.is_24_hour = not self.is_24_hour
        self._apply_theme()
        self._refresh_clock_text()

    def _get_greeting(self, current_hour: int) -> str:
        """Return a greeting based on the time of day."""
        if 5 <= current_hour < 12:
            return "Good Morning"
        if 12 <= current_hour < 17:
            return "Good Afternoon"
        if 17 <= current_hour < 21:
            return "Good Evening"
        return "Good Night"

    def _refresh_clock_text(self) -> None:
        """Refresh the current time, date, and greeting text."""
        current_time = time.localtime()
        time_pattern = "%H:%M:%S" if self.is_24_hour else "%I:%M:%S %p"
        formatted_time = time.strftime(time_pattern, current_time)

        # A subtle blink effect makes the separators feel alive without being distracting.
        if self.blink_visible:
            display_time = formatted_time
        else:
            display_time = formatted_time.replace(":", " ")

        self.blink_visible = not self.blink_visible
        self.time_text.set(display_time)
        self.date_text.set(time.strftime("%A, %d %B %Y", current_time))
        self.greeting_text.set(self._get_greeting(current_time.tm_hour))

    def update_time(self) -> None:
        """Refresh the displayed time and date every second."""
        try:
            self._refresh_clock_text()
        except Exception as error:
            self.time_text.set("Time unavailable")
            self.date_text.set("Please try again")
            self.greeting_text.set("Something went wrong")
            if not self.error_dialog_open:
                self.error_dialog_open = True
                self.root.after(100, lambda: self._show_error(error))
        finally:
            self.update_job = self.root.after(1000, self.update_time)

    def _show_error(self, error: Exception) -> None:
        """Display runtime errors without crashing the application."""
        try:
            messagebox.showerror("Clock Error", f"An unexpected error occurred:\n{error}")
        except tk.TclError:
            # If dialogs are not available, keep the app running silently.
            pass
        finally:
            self.error_dialog_open = False

    def _on_close(self) -> None:
        """Cancel pending callbacks before closing the window."""
        if self.update_job is not None:
            self.root.after_cancel(self.update_job)
            self.update_job = None
        self.root.destroy()


def main() -> None:
    """Launch the digital clock application."""
    try:
        root = tk.Tk()
        DigitalClockApp(root)
        root.mainloop()
    except tk.TclError as error:
        raise SystemExit(f"Unable to start the Tkinter application: {error}") from error


if __name__ == "__main__":
    main()
