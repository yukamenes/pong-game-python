# 🏓 Pong Game (Python Turtle + Pygame Sound)

A classic **Pong game** built with Python using the `turtle` module for graphics
and `pygame` for sound effects.

This project was created as part of the **100 Days of Code: The Complete Python Pro Bootcamp** course.

---

## 🎮 Features

* Two-player gameplay
* Smooth paddle controls
* Ball acceleration over time
* Dynamic ball color based on speed
* Sound effects on paddle hit
* Score tracking system
* Game over screen with winner announcement

---

## 🎨 Visual Feedback

The ball changes color depending on its speed:

* ⚪ Slow → White
* 🟡 Medium → Yellow
* 🟠 Fast → Orange
* 🔴 Very Fast → Red

---

## 🔊 Sound Effects

* Paddle collisions trigger sound effects using `pygame.mixer`
* Sound files are stored in:

```plaintext
assets/sounds/
```

---

## 🕹 Controls

| Player       | Keys  |
| ------------ | ----- |
| Left Player  | W / S |
| Right Player | ↑ / ↓ |

---

## 📸 Screenshots

![Gameplay](assets/screenshots/gameplay.png)
![Game Over](assets/screenshots/game_over.png)

---

## 📁 Project Structure

```plaintext
pong-game/
│
├── main.py
├── paddle.py
├── ball.py
├── scoreboard.py
│
├── assets/
│   ├── sounds/
│   │   └── ball_hit_sound.mp3
│   └── screenshots/
│       ├── gameplay.png
│       └── game_over.png
```

---

## 🚀 How to Run

1. Install Python (3.x)
2. Install dependencies:

```bash
pip install pygame
```

3. Run the game:

```bash
python main.py
```

---

## 🧠 How It Works

* The game loop updates positions of all objects every frame
* The ball bounces off walls and paddles
* Each paddle hit increases ball speed
* Ball color reflects its current speed
* When a player misses the ball, the opponent scores
* The game ends when a player reaches the maximum score

---

## ✨ Author

Created as part of a Python learning journey.

