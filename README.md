# Network Speed Widget

A lightweight Windows 11 desktop widget that shows live network upload/download speed in the bottom-right corner of the screen.

## Features
- Frameless, always-on-top, and semi-transparent UI.
- Auto-switches between KB/s and MB/s.
- System tray icon with a "Quit" option.
- Draggable interface.

## Installation

1. Install the required Python packages:
   ```cmd
   pip install -r requirements.txt
   ```

2. Run the script directly to test:
   ```cmd
   python widget.py
   ```

## Packaging into a Standalone Executable

You can package this widget into a standalone `.exe` using PyInstaller.

1. Install PyInstaller:
   ```cmd
   pip install pyinstaller
   ```

2. Build the `.exe` file (the `--noconsole` flag hides the terminal, and `--onefile` bundles it into a single executable):
   ```cmd
   pyinstaller --noconsole --onefile widget.py
   ```

3. Find your standalone application inside the `dist/` directory as `widget.exe`.

## Running on Startup

To have the widget launch automatically when you log into Windows:

1. Press `Win + R` to open the Run dialog.
2. Type `shell:startup` and press Enter. This will open your Startup folder.
3. Create a shortcut to the generated `widget.exe` file (from the `dist` folder) and place the shortcut into this Startup folder.
