## Классы для боевой системы
## Здесь определены все основные объекты: карты, враги, действия и т.д.

init python:
    import json
    import os
    
    ## ============================================================================
    ## КЛАСС КАРТЫ (Card)
    ## ============================================================================
    ## Представляет карту действия игрока
    
    class Card:
        """
        Класс для карты действия игрока.
        
        Параметры:
        - name: название карты (например, "Удар мечом")
        - card_type: тип карты ("attack", "defense", "heal", "special")
        - base_value: базовое значение (урон для атаки, защита для защиты и т.д.)
        - keywords: список вторичных эффектов (например, ["activator", "poison"])
        - image: путь к изображению карты
        - description: описание карты
        """
        
        def __init__(self, name, card_type, base_value=0, keywords=None, image=None, description=""):
            self.name = name
            self.card_type = card_type  # "attack", "defense", "heal", "special"
            self.base_value = base_value
            self.keywords = keywords if keywords else []
            self.image = image if image else "images/cards/default_card.png"
            self.description = description
            
        def get_actual_value(self, combo_count=0):
            """
            Вычисляет актуальное значение карты с учетом комбо
            """
            value = self.base_value
            if "combo" in self.keywords:
                value += combo_count
            return value
            
        def to_dict(self):
            """Преобразует карту в словарь для сохранения"""
            return {
                "name": self.name,
                "card_type": self.card_type,
                "base_value": self.base_value,
                "keywords": self.keywords,
                "image": self.image,
                "description": self.description
            }
            
        @staticmethod
        def from_dict(data):
            """Создает карту из словаря"""
            return Card(
                name=data["name"],
                card_type=data["card_type"],
                base_value=data["base_value"],
                keywords=data.get("keywords", []),
                image=data.get("image"),
                description=data.get("description", "")
            )
    
    ## ============================================================================
    ## КЛАСС ДЕЙСТВИЯ ВРАГА (EnemyAction)
    ## ============================================================================
    ## Представляет одно действие, которое может совершить враг
    
    class EnemyAction:
        """
        Класс для действия врага.
        
        Параметры:
        - action_type: тип действия ("attack", "defend", "special")
        - value: значение действия (урон, защита и т.д.)
        - description: описание того, что делает враг
        """
        
        def __init__(self, action_type, value, description=""):
            self.action_type = action_type  # "attack", "defend", "special"
            self.value = value
            self.description = description if description else self.get_default_description()
            
        def get_default_description(self):
            """Генерирует описание по умолчанию"""
            if self.action_type == "attack":
                return f"Атакует на {self.value} урона"
            elif self.action_type == "defend":
                return f"Получает {self.value} брони"
            else:
                return "Особое действие"
                
        def to_dict(self):
            """Преобразует действие в словарь"""
            return {
                "action_type": self.action_type,
                "value": self.value,
                "description": self.description
            }
            
        @staticmethod
        def from_dict(data):
            """Создает действие из словаря"""
            return EnemyAction(
                action_type=data["action_type"],
                value=data["value"],
                description=data.get("description", "")
            )
    
    ## ============================================================================
    ## КЛАСС ВРАГА (Enemy)
    ## ============================================================================
    ## Представляет врага в бою
    
    class Enemy:
        """
        Класс для врага.
        
        Параметры:
        - name: название врага (например, "Гоблин")
        - max_health: максимальное здоровье
        - actions: список объектов EnemyAction
        - timer_duration: длительность таймера в секундах
        - sprite: путь к изображению врага
        - loop_start: с какого действия начинать цикл (индекс, начиная с 0)
        - loop_end: на каком действии заканчивать цикл (индекс)
        """
        
        def __init__(self, name, max_health, actions, timer_duration=5.0, sprite=None, 
                     loop_start=0, loop_end=None, special_effects=None):
            self.name = name
            self.max_health = max_health
            self.current_health = max_health
            self.armor = 0
            self.actions = actions if actions else []
            self.timer_duration = timer_duration
            self.current_timer = timer_duration
            self.sprite = sprite if sprite else "images/enemies/default_enemy.png"
            self.current_action_index = 0
            self.loop_start = loop_start
            self.loop_end = loop_end if loop_end is not None else len(actions) - 1
            self.special_effects = special_effects if special_effects else []
            self.activation_count = 0  # Счетчик активаций врага
            
        def get_current_action(self):
            """Возвращает текущее действие врага"""
            if not self.actions:
                return None
            return self.actions[self.current_action_index]
            
        def advance_action(self):
            """Переходит к следующему действию"""
            if not self.actions:
                return
                
            self.current_action_index += 1
            
            # Проверка цикла
            if self.current_action_index > self.loop_end:
                self.current_action_index = self.loop_start
                
        def take_damage(self, damage):
            """Получает урон"""
            if damage <= 0:
                return 0
                
            actual_damage = damage
            
            # Сначала урон по броне
            if self.armor > 0:
                if self.armor >= actual_damage:
                    self.armor -= actual_damage
                    return 0
                else:
                    actual_damage -= self.armor
                    self.armor = 0
                    
            # Потом по здоровью
            self.current_health -= actual_damage
            return actual_damage
            
        def is_alive(self):
            """Проверяет, жив ли враг"""
            return self.current_health > 0
            
        def to_dict(self):
            """Преобразует врага в словарь для сохранения"""
            return {
                "name": self.name,
                "max_health": self.max_health,
                "actions": [action.to_dict() for action in self.actions],
                "timer_duration": self.timer_duration,
                "sprite": self.sprite,
                "loop_start": self.loop_start,
                "loop_end": self.loop_end,
                "special_effects": self.special_effects
            }
            
        @staticmethod
        def from_dict(data):
            """Создает врага из словаря"""
            actions = [EnemyAction.from_dict(a) for a in data.get("actions", [])]
            return Enemy(
                name=data["name"],
                max_health=data["max_health"],
                actions=actions,
                timer_duration=data.get("timer_duration", 5.0),
                sprite=data.get("sprite"),
                loop_start=data.get("loop_start", 0),
                loop_end=data.get("loop_end"),
                special_effects=data.get("special_effects", [])
            )
    
    ## ============================================================================
    ## КЛАСС ИГРОКА (Player)
    ## ============================================================================
    ## Представляет игрока в бою
    
    class Player:
        """
        Класс для игрока.
        
        Параметры:
        - max_health: максимальное здоровье
        - deck: колода карт (список объектов Card)
        - epic_ability: эпик способность (пока None)
        """
        
        def __init__(self, max_health=100, deck=None, epic_ability=None):
            self.max_health = max_health
            self.current_health = max_health
            self.armor = 0
            self.deck = deck if deck else []
            self.hand = []
            self.discard_pile = []
            self.epic_ability = epic_ability
            self.epic_cooldown = 0
            self.hand_locked = False  # Блокировка использования карт
            self.combo_count = 0  # Счетчик комбо
            
        def take_damage(self, damage):
            """Получает урон"""
            if damage <= 0:
                return 0
                
            actual_damage = damage
            
            # Сначала урон по броне
            if self.armor > 0:
                if self.armor >= actual_damage:
                    self.armor -= actual_damage
                    return 0
                else:
                    actual_damage -= self.armor
                    self.armor = 0
                    
            # Потом по здоровью
            self.current_health -= actual_damage
            return actual_damage
            
        def heal(self, amount):
            """Лечит игрока"""
            old_health = self.current_health
            self.current_health = min(self.current_health + amount, self.max_health)
            return self.current_health - old_health
            
        def gain_armor(self, amount):
            """Получает броню"""
            self.armor += amount
            
        def is_alive(self):
            """Проверяет, жив ли игрок"""
            return self.current_health > 0
    
    ## ============================================================================
    ## КЛАСС СЦЕНАРИЯ БИТВЫ (BattleScenario)
    ## ============================================================================
    ## Представляет полный сценарий битвы
    
    class BattleScenario:
        """
        Класс для сценария битвы.
        
        Параметры:
        - name: название сценария
        - description: описание (текст в левом верхнем углу)
        - enemies: список врагов (объекты Enemy)
        - player_deck: колода игрока (список объектов Card)
        - player_starting_hand: начальная рука (список индексов карт из колоды)
        - win_condition: условие победы
        - lose_condition: условие поражения
        """
        
        def __init__(self, name, description="", enemies=None, player_deck=None,
                     player_max_health=100, win_condition=None, lose_condition=None):
            self.name = name
            self.description = description
            self.enemies = enemies if enemies else []
            self.player_deck = player_deck if player_deck else []
            self.player_max_health = player_max_health
            self.win_condition = win_condition if win_condition else {"type": "standard"}
            self.lose_condition = lose_condition if lose_condition else {"type": "standard"}
            
        def to_dict(self):
            """Преобразует сценарий в словарь для сохранения"""
            return {
                "name": self.name,
                "description": self.description,
                "enemies": [enemy.to_dict() for enemy in self.enemies],
                "player_deck": [card.to_dict() for card in self.player_deck],
                "player_max_health": self.player_max_health,
                "win_condition": self.win_condition,
                "lose_condition": self.lose_condition
            }
            
        @staticmethod
        def from_dict(data):
            """Создает сценарий из словаря"""
            enemies = [Enemy.from_dict(e) for e in data.get("enemies", [])]
            player_deck = [Card.from_dict(c) for c in data.get("player_deck", [])]
            return BattleScenario(
                name=data["name"],
                description=data.get("description", ""),
                enemies=enemies,
                player_deck=player_deck,
                player_max_health=data.get("player_max_health", 100),
                win_condition=data.get("win_condition", {"type": "standard"}),
                lose_condition=data.get("lose_condition", {"type": "standard"})
            )
    
    ## ============================================================================
    ## ФУНКЦИИ ДЛЯ СОХРАНЕНИЯ И ЗАГРУЗКИ
    ## ============================================================================
    
    def save_custom_cards():
        """Сохраняет пользовательские карты в persistent"""
        # Карты уже хранятся в persistent.custom_cards
        renpy.save_persistent()
        
    def save_custom_enemies():
        """Сохраняет пользовательских врагов в persistent"""
        # Враги уже хранятся в persistent.custom_enemies
        renpy.save_persistent()
        
    def save_custom_scenarios():
        """Сохраняет пользовательские сценарии в persistent"""
        # Сценарии уже хранятся в persistent.custom_scenarios
        renpy.save_persistent()
    
    ## ============================================================================
    ## СТАРТОВЫЕ ДАННЫЕ
    ## ============================================================================
    ## Создаем базовые карты и врагов для тестирования
    
    def create_default_content():
        """Создает базовый контент, если его нет"""
        
        # Проверяем, есть ли уже контент
        if not hasattr(persistent, 'custom_cards') or persistent.custom_cards is None:
            persistent.custom_cards = []
            
        if not hasattr(persistent, 'custom_enemies') or persistent.custom_enemies is None:
            persistent.custom_enemies = []
            
        if not hasattr(persistent, 'custom_scenarios') or persistent.custom_scenarios is None:
            persistent.custom_scenarios = []
        
        # Если карт нет, создаем базовые
        if len(persistent.custom_cards) == 0:
            basic_cards = [
                Card("Удар", "attack", 3, [], None, "Наносит 3 урона").to_dict(),
                Card("Блок", "defense", 5, [], None, "Дает 5 брони").to_dict(),
                Card("Лечение", "heal", 5, [], None, "Восстанавливает 5 здоровья").to_dict(),
            ]
            persistent.custom_cards = basic_cards
            
        # Если врагов нет, создаем базового
        if len(persistent.custom_enemies) == 0:
            goblin_actions = [
                EnemyAction("attack", 5, "Бьет на 5 урона").to_dict(),
                EnemyAction("defend", 3, "Получает 3 брони").to_dict(),
            ]
            goblin = Enemy("Гоблин", 30, [EnemyAction.from_dict(a) for a in goblin_actions], 5.0).to_dict()
            persistent.custom_enemies = [goblin]
            
        # Если сценариев нет, создаем базовый
        if len(persistent.custom_scenarios) == 0:
            # Создаем базовую колоду: 5 ударов, 3 блока, 2 лечения
            deck_cards = []
            for i in range(5):
                deck_cards.append(persistent.custom_cards[0])  # Удар
            for i in range(3):
                deck_cards.append(persistent.custom_cards[1])  # Блок
            for i in range(2):
                deck_cards.append(persistent.custom_cards[2])  # Лечение
                
            scenario = BattleScenario(
                name="Первый бой",
                description="Ваш первый противник - гоблин!",
                enemies=[Enemy.from_dict(persistent.custom_enemies[0])],
                player_deck=[Card.from_dict(c) for c in deck_cards],
                player_max_health=100
            ).to_dict()
            
            persistent.custom_scenarios = [scenario]
        
        renpy.save_persistent()

## Вызываем создание базового контента при старте игры
init python:
    create_default_content()
