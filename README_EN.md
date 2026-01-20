# Card Combat Visual Novel - Prototype v1.0

A Ren'Py-based visual novel with real-time card combat system and built-in editor.

## 🎯 Project Status

**Status**: ✅ Working Prototype  
**Version**: 1.0  
**Date**: January 2025  

## ✨ Features

### ✅ Implemented
- **Card Editor** - Create custom cards with types, values, and effects
- **Real-time Combat** - Timer-based enemy activation system
- **Deck System** - Hand, deck, and discard pile mechanics
- **Enemy System** - Enemies with health, armor, timers, and action sequences
- **Save System** - Persistent storage for user-created content
- **Hotkeys** - 1-5 for cards, R for redraw
- **3 Base Cards** - Strike, Block, Heal
- **1 Base Enemy** - Goblin with 2 actions
- **1 Base Scenario** - First Battle

### ⏳ Planned
- Enemy Editor
- Scenario Editor
- Image loading system
- Epic ability system
- Visual effects and animations
- Advanced card effects

## 🚀 Quick Start

1. **Download Ren'Py**: https://www.renpy.org/latest.html
2. **Open project** in Ren'Py Launcher
3. **Launch** the game
4. Try **Editor** → **Card Creation**
5. Try **Start Game** → **Test Battle**

## 📁 Project Structure

```
project/
├── game/
│   ├── script.rpy              # Main scenario
│   ├── combat_classes.rpy      # Data models (Card, Enemy, Player, etc.)
│   ├── combat_system.rpy       # Combat logic
│   ├── editor.rpy              # Editor UI
│   ├── screens.rpy             # UI screens
│   ├── gui.rpy                 # GUI styling
│   ├── options.rpy             # Game settings
│   └── images/                 # Images folder
├── START_HERE.md               # 👈 Start here!
├── QUICK_START_RU.md          # Detailed guide (Russian)
├── README.md                   # Full documentation (Russian)
├── ARCHITECTURE.md             # Technical documentation
└── NEXT_STEPS.md              # Development roadmap
```

## 🎮 How to Play

### In Battle:
- Click card → Click enemy to use
- Or press **1-5** to select card, then click enemy
- Press **R** to redraw hand (discard all, draw 3 new)
- Enemy timer counts down - when 0, enemy attacks
- Using card on enemy increases its timer by 0.5s
- Win: All enemies dead
- Lose: Player health = 0

### Controls:
- **1-5** - Select card from hand
- **R** - Redraw hand
- **Shift+D** - Developer menu
- **Shift+R** - Reload scripts

## 🛠️ For Developers

### Architecture:
- **Data-driven design** - All content as serializable data structures
- **Persistent storage** - User content survives game restarts
- **Modular structure** - Easy to extend with new features
- **Well-documented** - Detailed comments and documentation

### Extension Points:
- Add new card types in `combat_system.rpy` → `use_card_on_enemy()`
- Add new keywords in `editor.rpy` and `combat_system.rpy`
- Add new enemy action types in `combat_system.rpy` → `activate_enemy()`
- Add win/lose conditions in `combat_system.rpy` → `check_battle_end()`

### Tech Stack:
- **Engine**: Ren'Py 7.4+ / 8.x
- **Language**: Ren'Py Script + Python
- **Storage**: Ren'Py Persistent
- **Version Control**: Git

## 📖 Documentation

- **START_HERE.md** - Start here! (Russian)
- **QUICK_START_RU.md** - Detailed beginner guide (Russian)
- **README.md** - Full documentation (Russian)
- **ARCHITECTURE.md** - Technical documentation (English)
- **NEXT_STEPS.md** - Development roadmap (Russian)
- **CHEATSHEET.md** - Quick reference (Russian)

## 🎨 Screenshots

*No screenshots yet - this is a prototype with placeholder graphics*

Currently:
- Enemies displayed as red squares
- Cards displayed as blue rectangles
- Functional but not visually polished

## 📊 Statistics

- **Files**: 17 total (7 code, 8 docs, 2 config)
- **Lines of code**: ~1500+
- **Classes**: 5 (Card, Enemy, EnemyAction, Player, BattleScenario)
- **Screens**: ~10
- **Development time**: ~2-3 hours

## 🔜 Roadmap

### Phase 1: Enemy Editor (Next)
- Create enemies with custom stats
- Define action sequences
- Configure loop points
- Upload enemy sprites

### Phase 2: Scenario Editor
- Build player deck from cards
- Select enemies for battle
- Set win/lose conditions
- Save custom scenarios

### Phase 3: Image System
- File browser for images
- Display card images
- Display enemy sprites
- Preview system

### Phase 4: Visual Polish
- Enemy red glow at 50%+ timer
- Attack animations
- Damage numbers
- Sound effects

## 🤝 Contributing

This is a prototype for a specific project. Not currently open for contributions.

## 📄 License

Private project - no license specified.

## 🆘 Support

Check documentation:
1. **QUICK_START_RU.md** - Detailed guide
2. **log.txt** - Check for errors
3. **Shift+D** in game - Developer menu

## 🎉 Credits

- **Engine**: Ren'Py (https://www.renpy.org/)
- **Developer**: AI Assistant
- **Date**: January 2025

---

**For Russian documentation, see START_HERE.md or QUICK_START_RU.md**
