#!/usr/bin/env python3
"""
Stars War Game Launcher
This script ensures the game runs from the correct directory.
"""

import os
import sys
import subprocess

def main():
    # Get the directory where this script is located
    script_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Change to the game directory
    os.chdir(script_dir)
    
    # Run the main game
    try:
        from main import *
        game = Game()
        game.main_menu()
    except Exception as e:
        print(f"Error running the game: {e}")
        print("Please make sure you're running this from the Stars War directory.")
        input("Press Enter to exit...")
        sys.exit(1)

if __name__ == "__main__":
    main()
