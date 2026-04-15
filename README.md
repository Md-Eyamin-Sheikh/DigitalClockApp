# Digital Clock

A professional and modern desktop digital clock application built with Python and Tkinter.

## Features

- Live clock display with automatic updates every second
- 12-hour and 24-hour time format toggle
- Current date display in a clean readable format
- Dynamic greeting message based on the time of day
- Modern dark and light theme switch
- Fixed-size centered desktop window
- Digital-style font fallback support when available
- Optional custom window icon support
- Basic error handling to keep the app stable


## Technologies Used

- Python 3
- Tkinter
- Built-in `time` module

## Project Structure

```text
DigitalClock/
├── DigitalClock.py
└── README.md
```

## How to Run

1. Make sure Python 3 is installed on your system.
2. Open a terminal in the project folder.
3. Run:

```bash
python3 DigitalClock.py
```

## Application Highlights

- The clock updates every second using Tkinter's `after()` method.
- The time is displayed in `HH:MM:SS AM/PM` by default.
- You can switch to 24-hour format from the app window.
- The interface uses contrasting colors for a modern and professional look.
- The window is designed as a standalone desktop application.

## Optional Custom Icon

If you want to use a custom app icon, place one of these files in the project folder:

- `clock_icon.png`
- `clock_icon.ico`

The application will use it automatically if available.

## Optional Packaging with PyInstaller

You can package the application into an executable with PyInstaller:

```bash
pip install pyinstaller
pyinstaller --onefile --windowed DigitalClock.py
```

After packaging, the executable will be created inside the `dist/` folder.

## Notes

- Some digital fonts such as `DS-Digital` or `Digital-7` may improve the visual style if installed on your system.
- If those fonts are not installed, the app uses a readable fallback font automatically.
- Tkinter is included with most standard Python installations.

## Author

Created as a modern Python Tkinter desktop clock project.
