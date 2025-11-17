# Rally of the Fallen - Prototype

A 3D action-racing game prototype where chaos meets strategy!

## 🎮 Features in This Prototype

- **3D Racing**: Full 3D environment with player and AI opponent
- **Disaster System**: Tsunami that chases players mid-race
- **Hero Mechanics**: Last place player becomes "The Hero" with special abilities
- **Jetpack Mode**: Hero can fly above the race after completing minigame
- **Dynamic Camera**: Follows player with cinematic angles
- **Real-time Physics**: Speed, acceleration, turning mechanics
- **60-second Race**: Complete race experience with phases

## 🚀 Quick Start

### Installation

```bash
# Install dependencies
pip install -r requirements.txt

# Run the game
python game.py
```

### Controls

- **W / UP Arrow** - Accelerate
- **S / DOWN Arrow** - Brake/Reverse
- **A / LEFT Arrow** - Turn Left
- **D / RIGHT Arrow** - Turn Right
- **ESC** - Quit Game

## 🎯 Game Flow

1. **Racing Phase (0-20s)**: Race against AI opponent
2. **Disaster Phase (20s+)**: Tsunami wave approaches from behind
3. **Hero Selection**: Last place player becomes THE HERO
4. **Hero Minigame**: Auto-completes to unlock Jetpack Mode
5. **Jetpack Mode**: Hero flies above the race
6. **Finish**: Race to the finish line!

## 🏗 Technical Details

- **Engine**: Pygame + PyOpenGL
- **Graphics**: 3D OpenGL rendering
- **Physics**: Custom physics system
- **Resolution**: 1280x720
- **FPS**: 60

## 🎨 Game Elements

### Car Classes (Bruiser - Implemented)
- High HP tank-style vehicle
- Moderate speed
- Strong presence

### Disaster (Tidebringer - Tsunami)
- Wave approaches from behind
- Slows down caught players
- Triggers hero selection

### Hero System
- Last place = Hero
- Minigame auto-completes
- Jetpack mode grants flight

## 🔮 Future Expansions

This prototype demonstrates core mechanics. Full game would include:
- Multiple car classes (Speedo, Phantom, Engineer, etc.)
- More disasters (Voltstorm, Shatterroot, Frostveil, etc.)
- Enemy invasion phase
- Multiplayer support
- Power-ups and abilities
- Trust/betrayal mechanics
- The Entertainer narrator
- Full progression system

## 📝 Notes

- This is a single-player prototype with 1 AI opponent
- Simplified physics for demonstration
- Hero minigame auto-completes (full version would be interactive)
- Race duration: 60 seconds
- Track length: 200 units

## 🎭 Lore

*"Welcome to Rally of the Fallen, where racing is just the beginning. 
The Tidebringer has awakened, and only The Hero can save you now... 
or doom you all. Let's see what you're made of."*

— The Entertainer

---

**Enjoy the chaos!** 🏁🌊
