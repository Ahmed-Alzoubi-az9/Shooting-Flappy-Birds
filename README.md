# Shooting Flappy Birds

A 2D side-scrolling arcade shooter game built with Python and Pygame, featuring a start screen, animated enemy birds, sound effects, background music, and an MVC-structured codebase.

## Screenshots

### Start Screen
![Start Screen](screenshots/start_screen.png)

### Gameplay & Shooting
![Gameplay](screenshots/gameplay.png)

### Active Combat & HUD
![Active Combat & HUD](screenshots/gameplay_action.png)

## Features

- Dedicated start screen with a clickable Start button before gameplay begins
- 4-directional player movement (`Up`, `Down`, `Left`, `Right` arrow keys) bounded within the screen
- Projectile shooting (`Spacebar`) limited to 3 active bullets on screen at a time
- Randomized enemy bird spawning from 5 distinct bird sprites with varied heights and speeds
- Real-time HUD displaying remaining lives (`Lives: 3`) and current score (`Score`)
- Collision detection for bullet-bird hits (scoring points) and ship-bird hits (losing lives until Game Over)
- Looping background music (`background_music.mp3`) with shooting and hit sound effects (`shoot.wav`, `hit.wav`)
- Fixed 60 FPS game loop and cached image/sound loading via `AssetLoader`
- Clean MVC-inspired separation across configuration, models, views, controllers, and utilities

## Technologies

- Python 3
- Pygame
- `pygame.mixer` (background music & sound effects)
- `pygame.sprite` (sprite groups & collision detection)
- MVC Architecture (Config, Models, Views, Controllers, Utils)

## Project Structure

- `assets/` (images and sound effects)
- `config/` (`settings.py` for window setup, gameplay tuning, and asset paths)
- `controllers/` (`start_controller.py`, `game_controller.py`)
- `models/` (`bird.py`, `bullet.py`, `game_state.py`, `ship.py`)
- `utils/` (`loader.py` for cached asset loading)
- `views/` (`button.py`, `game_view.py`, `start_view.py`)
- `screenshots/`
- `main.py`
- `README.md`

## Notes

> **Note:** This is a university project built in Python using Pygame. It was created for learning purposes to practice object-oriented programming, game loops, sprite collision detection, audio playback, asset caching, and organizing a Python application with an MVC-style project structure.
