# Architecture Documentation - Card Combat Visual Novel

## Overview

This is a Ren'Py-based visual novel with a real-time card combat minigame and built-in editor. The architecture is designed to be highly extensible for adding new cards, enemies, battle mechanics, and scenarios.

## Core Design Principles

1. **Data-Driven Design**: All content (cards, enemies, scenarios) is defined as data structures that can be created/edited in-game
2. **Persistent Storage**: User-created content survives game restarts via Ren'Py's `persistent` storage
3. **Separation of Concerns**: Clear separation between data models, game logic, and UI
4. **Extensibility**: Easy to add new card effects, enemy behaviors, and battle mechanics

## File Structure

### game/combat_classes.rpy
**Purpose**: Data models and serialization

**Classes**:
- `Card`: Player action cards
  - Properties: name, card_type, base_value, keywords, image, description
  - Methods: `get_actual_value()`, `to_dict()`, `from_dict()`
  
- `EnemyAction`: Individual enemy actions
  - Properties: action_type, value, description
  - Methods: `to_dict()`, `from_dict()`
  
- `Enemy`: Enemy combatants
  - Properties: name, max_health, current_health, armor, actions, timer_duration, sprite, loop_start, loop_end, special_effects
  - Methods: `get_current_action()`, `advance_action()`, `take_damage()`, `is_alive()`, `to_dict()`, `from_dict()`
  
- `Player`: Player character
  - Properties: max_health, current_health, armor, deck, hand, discard_pile, epic_ability, epic_cooldown, hand_locked, combo_count
  - Methods: `take_damage()`, `heal()`, `gain_armor()`, `is_alive()`
  
- `BattleScenario`: Complete battle configuration
  - Properties: name, description, enemies, player_deck, player_max_health, win_condition, lose_condition
  - Methods: `to_dict()`, `from_dict()`

**Functions**:
- `create_default_content()`: Creates default cards, enemies, and scenarios on first run
- `save_custom_cards()`, `save_custom_enemies()`, `save_custom_scenarios()`: Persistence helpers

### game/combat_system.rpy
**Purpose**: Combat logic and combat screen

**Labels**:
- `combat_start`: Entry point for combat, initializes battle state
- `combat_won`: Called when player wins
- `combat_lost`: Called when player loses

**Screens**:
- `combat_screen()`: Main combat UI
  - Displays enemies (top)
  - Displays player info (center bottom)
  - Displays hand (bottom)
  - Shows enemy info on hover
  - Timer-based updates (0.1s interval)

**Functions**:
- `update_combat(dt)`: Called every 0.1s, updates enemy timers and checks battle end
- `activate_enemy(enemy)`: Executes enemy action when timer expires
- `use_card_on_enemy(card_index, enemy_index)`: Applies card effect to target
- `redraw_hand()`: Discards hand and draws 3 new cards
- `draw_card()`: Draws one card from deck to hand
- `check_battle_end()`: Checks win/lose conditions

**Global Variables**:
- `current_battle_scenario`: Currently loaded scenario
- `battle_player`: Player instance for current battle
- `battle_enemies`: List of enemy instances
- `battle_time`: Elapsed battle time
- `selected_card_index`: Currently selected card
- `battle_result`: "won", "lost", or None

### game/editor.rpy
**Purpose**: In-game editor UI

**Screens**:
- `editor_main()`: Main editor menu with 4 tabs
- `editor_cards()`: Card creation/editing interface
  - Input fields for card properties
  - Keyword selection (checkboxes)
  - List of created cards with delete buttons
- `editor_enemies()`: Enemy creation (placeholder, to be implemented)
- `editor_scenarios()`: Scenario creation (placeholder, to be implemented)
- `editor_test_battle()`: Select and launch battle scenarios
- `select_card_type_popup()`: Modal for selecting card type

**Functions**:
- `add_custom_card()`: Creates and saves new card
- `delete_custom_card(index)`: Removes card from persistent storage
- `start_battle(scenario)`: Launches combat with specified scenario

### game/script.rpy
**Purpose**: Main game flow and entry points

**Labels**:
- `start`: Main entry point, shows initial menu
- `test_combat_scenario`: Placeholder for test battles

### game/screens.rpy
**Purpose**: General UI screens

**Screens**:
- `main_menu()`: Game's main menu
- `preferences()`: Settings screen
- `notify(message)`: Toast notification system

### game/gui.rpy
**Purpose**: UI styling and theming

**Defines**:
- Color scheme (accent, idle, hover, selected, insensitive)
- Button styling
- Text styling
- Frame styling

### game/options.rpy
**Purpose**: Game configuration

**Defines**:
- Game name, version, developer mode
- Screen resolution
- Persistent storage paths

## Data Flow

### Combat Initialization
```
editor_test_battle() 
  → start_battle(scenario)
    → combat_start label
      → Initialize battle_player from scenario
      → Initialize battle_enemies from scenario
      → Shuffle deck, draw 3 cards
      → Show combat_screen()
```

### Combat Loop
```
combat_screen() timer (every 0.1s)
  → update_combat(dt)
    → Update enemy timers
    → If enemy.timer <= 0:
        activate_enemy(enemy)
    → check_battle_end()
      → If all enemies dead: battle_result = "won"
      → If player dead: battle_result = "lost"
      → Hide screen, return to combat_start
```

### Card Usage
```
Player clicks card
  → selected_card_index = card_index
Player clicks enemy
  → use_card_on_enemy(card_index, enemy_index)
    → Apply card effect based on card_type
    → Increase enemy timer by 0.5s
    → Apply card keywords (activator, removal, combo)
    → Remove card from hand
    → Add to discard_pile (unless removal keyword)
    → selected_card_index = None
```

### Deck Management
```
Player presses R or clicks "Redraw"
  → redraw_hand()
    → Move all hand cards to discard_pile
    → Call draw_card() 3 times
      → If deck empty:
          Shuffle discard_pile → deck
      → Move top card from deck to hand
```

## Persistence System

### Storage Format
All custom content is stored in Ren'Py's `persistent` namespace:
- `persistent.custom_cards` - List of card dictionaries
- `persistent.custom_enemies` - List of enemy dictionaries
- `persistent.custom_scenarios` - List of scenario dictionaries

### Serialization
Objects implement `.to_dict()` and `.from_dict()` methods for conversion between Python objects and serializable dictionaries.

Example:
```python
# Creating and saving a card
card = Card("Fireball", "attack", 10, ["removal"], "images/fireball.png", "Big damage")
persistent.custom_cards.append(card.to_dict())
renpy.save_persistent()

# Loading a card
card_dict = persistent.custom_cards[0]
card = Card.from_dict(card_dict)
```

## Extension Points

### Adding New Card Types
1. Add type to `Card.card_type` validation
2. Add handling in `use_card_on_enemy()` in combat_system.rpy
3. Add option in `select_card_type_popup()` in editor.rpy

### Adding New Card Keywords
1. Add keyword to checkboxes in `editor_cards()` screen
2. Add handling in `use_card_on_enemy()` function
3. Update `Card` documentation

### Adding New Enemy Action Types
1. Add type to `EnemyAction.action_type` validation
2. Add handling in `activate_enemy()` function
3. Add option in enemy editor (when implemented)

### Adding Custom Win/Lose Conditions
1. Add condition type to `BattleScenario.win_condition/lose_condition`
2. Add checking logic in `check_battle_end()`
3. Add UI option in scenario editor (when implemented)

### Adding Special Enemy Effects
1. Add effect to `Enemy.special_effects` list
2. Add handling in `activate_enemy()` or `update_combat()`
3. Add UI option in enemy editor (when implemented)

## Combat Mechanics

### Timer System
- Each enemy has `timer_duration` (default: 5.0 seconds)
- `current_timer` starts at `timer_duration`
- Decreases by `dt` every update (0.1s)
- When `current_timer <= 0`:
  - Enemy activates (performs action)
  - `current_timer` resets to `timer_duration`
- Using card on enemy increases its timer by 0.5s (max = timer_duration)

### Action Loop System
- Enemy has list of `actions` and `current_action_index`
- After activation, `advance_action()` increments index
- If index > `loop_end`, resets to `loop_start`
- Allows flexible action patterns (e.g., actions 0-5, then loop 2-5)

### Damage Calculation
```
take_damage(damage):
  if armor > 0:
    armor -= damage
    if armor < 0:
      health += armor  (overflow damage)
      armor = 0
  else:
    health -= damage
```

### Deck Cycling
- Deck starts shuffled
- Cards used → discard_pile
- Redraw: hand → discard_pile, then draw 3
- If deck empty when drawing: shuffle discard_pile → deck

## Future Enhancements

### Planned Features (Not Yet Implemented)
1. **Enemy Editor**
   - Create enemies with custom stats
   - Define action sequences
   - Upload enemy sprites
   - Set loop points

2. **Scenario Editor**
   - Build player deck from created cards
   - Select multiple enemies
   - Set custom win/lose conditions
   - Configure starting conditions

3. **Image Management**
   - File browser for selecting images
   - Preview uploaded images
   - Default placeholder images

4. **Epic Ability System**
   - Epic button with 30s cooldown
   - Different epic effects
   - Visual cooldown indicator

5. **Advanced Card Effects**
   - Full combo system (track combo count)
   - Poison, burn, status effects
   - Multi-target cards
   - Card transformations

6. **Visual Enhancements**
   - Enemy sprite display
   - Card image display
   - Red glow on enemies (50%+ timer)
   - Attack animations
   - Damage numbers

7. **Advanced Battle Conditions**
   - Survive X enemy activations
   - Deal Y damage to specific enemy
   - Time-based conditions
   - Custom victory/defeat scripts

## Debugging

### Developer Tools
- **Shift+D**: Developer menu
- **Shift+R**: Reload scripts (after editing .rpy files)
- **Shift+I**: Variable inspector
- **Shift+E**: Dialogue editor

### Logging
- Errors logged to `log.txt` in project root
- Use `renpy.notify()` for in-game messages
- Check `traceback.txt` for Python errors

### Testing
1. Create test cards in editor
2. Check `persistent.custom_cards` in variable inspector
3. Launch test battle from editor
4. Observe combat_screen() behavior
5. Check battle_result after combat

## Performance Considerations

- Timer updates at 0.1s intervals (10 FPS for combat logic)
- UI renders at full FPS (60 FPS default)
- Persistent data saved on modification (not every frame)
- Card/enemy lists iterated each update (keep count reasonable)

## Compatibility

- **Ren'Py Version**: 7.4+ or 8.x recommended
- **Python Version**: Ren'Py's bundled Python (2.7 or 3.x depending on Ren'Py version)
- **Platforms**: Windows, macOS, Linux (Ren'Py cross-platform)
