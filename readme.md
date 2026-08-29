# 和文タイプライター — Japanese Typewriter Simulator

> A mechanical Japanese typewriter simulator built with Python and PySide6.

Japanese typewriters were fascinating machines.

Unlike Western typewriters with a small keyboard, Japanese typewriters had to deal
with thousands of characters. Instead of assigning every character to a key, the
operator selected individual characters from a large type tray.

**Japanese Typewriter Simulator** recreates that experience as an interactive
desktop application.

---

## ✨ Features

- 🇯🇵 Large Japanese character tray
- 漢字 Kanji, Hiragana, Katakana and symbols
- 🖱️ Character selection system inspired by mechanical Japanese typewriters
- 📄 Virtual paper for typed text
- 🔊 Mechanical sound effects
- 🔔 Typewriter bell and carriage sounds
- 💾 Save typed documents
- 🎨 Retro typewriter-inspired interface
- ⚡ Built entirely with Python + PySide6

---

## 📸 Preview

![Japanese Typewriter Simulator](docs/images/typewriter.png)

---

## 🗾 The Character Tray

Traditional Japanese typewriters couldn't simply have one keyboard key for every
character.

Instead, thousands of metal character pieces were arranged inside a large tray.

This project recreates that concept using a **70 × 35 character grid**:

    70 columns × 35 rows
            =
       2450 positions

The tray contains:

- Kanji
- Hiragana
- Katakana
- Numbers
- Latin characters
- Japanese punctuation and symbols

---

## 🎮 How It Works

1. Move through the character tray.
2. Select the character you want.
3. The selected character is transferred to the virtual paper.
4. Continue selecting characters to compose Japanese text.
5. Save the finished document.

Mechanical sound effects accompany the interaction to make the simulator feel
closer to operating a physical machine.

---

## 🔊 Mechanical Audio

The simulator includes separate sounds for different parts of the machine:

    type.wav       Character strike
    move.wav       Selector movement
    carriage.wav   Carriage movement
    bell.wav       End-of-line bell

---

## 🛠️ Built With

- Python 3
- PySide6
- Qt
- Qt Multimedia

---

## 🚀 Installation

Clone the repository:

    git clone https://github.com/miashkalover-ops/Japanese-TypeWriter-Simulator.git

Enter the project:

    cd Japanese-TypeWriter-Simulator

Create a virtual environment:

    python -m venv env

Activate it:

Linux / macOS:

    source env/bin/activate

Windows:

    env\Scripts\activate

Install dependencies:

    pip install -r reqs.txt

Run:

    python src/main.py

---

## 📁 Project Structure

    Japanese-TypeWriter-Simulator/
    │
    ├── src/
    │   ├── audio/
    │   │   ├── sounds/
    │   │   │   ├── bell.wav
    │   │   │   ├── move.wav
    │   │   │   └── type.wav
    │   │   └── sound_manager.py
    │   │
    │   ├── data/
    │   │   ├── kanji.txt
    │   │   ├── kanji_table.py
    │   │   └── symbol.py
    │   │
    │   ├── UI/
    │   │   ├── character_grid.py
    │   │   ├── character_slug.py
    │   │   └── main_window.py
    │   │
    │   └── main.py
    │
    ├── reqs.txt
    ├── .gitignore
    └── README.md

---

## 💡 Why?

Modern Japanese text input is incredibly convenient.

But before computers and IMEs, typing Japanese was a completely different
mechanical process.

I built this project because I wanted to experience that unusual method of
writing rather than simply read about it.

The goal isn't just to display Japanese characters.

**The goal is to make selecting and typing them feel like operating a machine.**

---

## 🚧 Future Ideas

- [ ] Animated mechanical selector
- [ ] Carriage return animation
- [ ] Multiple historical character trays
- [ ] Paper textures
- [ ] Ink imperfections
- [ ] Adjustable mechanical audio
- [ ] Keyboard controls
- [ ] Full-screen typewriter mode
- [ ] Hardware version using physical controls
- [ ] Raspberry Pi version

---

## 📜 Historical Inspiration

Japanese typewriters used large trays containing thousands of individual type
elements. The operator moved a selector mechanism over the desired character
and transferred it onto paper.

This project is a software interpretation of that fascinating mechanical
approach.

---

## ❤️ Project Status

The simulator is actively being developed.

Current milestone:

    [████████████████░░░░] Working Prototype

The core typewriter, character tray, virtual paper and sound system are working.

---

## 📄 License

This project is open source.

See `LICENSE` for details.