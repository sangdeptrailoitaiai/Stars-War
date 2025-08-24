# Stars War Game

A space shooter game built with Python and Pygame.

## Requirements

- Python 3.6 or higher
- Pygame 2.0 or higher

## Installation

1. Make sure you have Python installed on your system
2. Install Pygame if you haven't already:
   ```
   pip install pygame
   ```

## How to Run

### Option 1: Run from the Stars War directory
```bash
cd "Stars War"
python main.py
```

### Option 2: Use the launcher script
```bash
python run_game.py
```

### Option 3: Run from parent directory
```bash
python "Stars War/main.py"
```

## Game Controls

### Player 1 (Left side):
- W, A, S, D: Move
- B: Shoot

### Player 2 (Right side):
- Arrow Keys: Move
- K: Shoot

### General:
- P: Pause game
- ESC: Exit

## Game Features

- Single player and 2-player modes
- Multiple difficulty levels (Easy, Medium, Hard)
- Boss battles
- Sound effects and background music
- Score tracking
- Explosion animations

## Troubleshooting

If you encounter any errors:

1. Make sure you're running the game from the correct directory
2. Check that all image and sound files are present
3. Ensure Pygame is properly installed
4. Try running the launcher script: `python run_game.py`

## File Structure

```
Stars War/
├── main.py              # Main game entry point
├── game.py              # Main game logic
├── gameobject.py        # Base game object class
├── starship.py          # Player ship class
├── ufo.py               # Enemy UFO class
├── boss.py              # Boss enemy class
├── meteor.py            # Meteor class
├── bullet.py            # Bullet class
├── background.py        # Background class
├── parameters.py        # Game constants and settings
├── image/               # Game assets
│   ├── Sound/           # Sound files
│   ├── Explosion/       # Explosion animations
│   ├── Boss/            # Boss sprites
│   ├── UFO/             # UFO sprites
│   └── Meteors/         # Meteor sprites
└── static/              # Font files
```

## Credits

This game was created as a Python project demonstrating game development with Pygame.
