# Lyric Display

A simple Python application that displays song lyrics with a typewriter effect. The app randomly selects a song from your collection and displays it letter by letter with smooth animations.

## Features

- 🎵 Random song selection from your song collection
- ⌨️ Typewriter effect for displaying lyrics
- ⏱️ Customizable animation speed
- 📁 Easy to add new songs

## Requirements

- Python 3.x
- No external dependencies (uses only built-in Python libraries)

## Installation

1. Clone or download this repository
2. Ensure you have Python 3.x installed
3. No additional packages need to be installed

## Usage

Simply run the application:

```bash
python app.py
```

The application will:
1. Randomly select a song file from the `songs` folder
2. Display the lyrics with a typewriter effect (0.05 seconds per letter)
3. Add a pause between lines (0.3 seconds)

## Project Structure

```
lyric/
├── app.py          # Main application file
├── ReadMe.md       # This file
└── songs/          # Directory containing song lyrics
    └── song1.txt   # Example song file
```

## Adding Songs

To add new songs to your collection:

1. Create a new `.txt` file in the `songs` folder
2. Add your lyrics to the file (one line per line of lyrics)
3. The application will automatically include it in the random selection

Example song file format:
```
Line 1 of lyrics
Line 2 of lyrics
Line 3 of lyrics
```

## Customization

You can customize the animation speed by modifying the delay values in `app.py`:

- `time.sleep(0.05)` - Delay between each letter (line 16)
- `time.sleep(0.3)` - Delay between each line (line 18)

Adjust these values to make the animation faster or slower.

## License

This project is open source and available for personal use.
