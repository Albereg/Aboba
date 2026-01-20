## Боевая система - основной экран боя
## Здесь происходит сам бой в реальном времени

## ============================================================================
## ГЛОБАЛЬНЫЕ ПЕРЕМЕННЫЕ БОЯ
## ============================================================================

## Переменные, которые используются во время боя
default current_battle_scenario = None
default battle_player = None
default battle_enemies = []
default battle_time = 0.0
default selected_card_index = None
default battle_result = None  # "won", "lost", None

## ============================================================================
## ЗАПУСК БОЕВОЙ СИСТЕМЫ
## ============================================================================

label combat_start:
    """
    Точка входа в бой. Вызывается при запуске сценария битвы.
    """
    
    # Проверяем, что сценарий загружен
    if current_battle_scenario is None:
        "Ошибка: сценарий битвы не загружен!"
        jump start
    
    # Инициализируем бой
    python:
        # Создаем игрока на основе сценария
        battle_player = Player(
            max_health=current_battle_scenario.player_max_health,
            deck=list(current_battle_scenario.player_deck)  # копируем колоду
        )
        
        # Перемешиваем колоду
        import random
        random.shuffle(battle_player.deck)
        
        # Берем 3 карты в руку
        for i in range(3):
            if battle_player.deck:
                battle_player.hand.append(battle_player.deck.pop(0))
        
        # Создаем врагов (копируем, чтобы не изменять оригиналы)
        battle_enemies = []
        for enemy_template in current_battle_scenario.enemies:
            import copy
            new_enemy = Enemy(
                name=enemy_template.name,
                max_health=enemy_template.max_health,
                actions=copy.deepcopy(enemy_template.actions),
                timer_duration=enemy_template.timer_duration,
                sprite=enemy_template.sprite,
                loop_start=enemy_template.loop_start,
                loop_end=enemy_template.loop_end,
                special_effects=list(enemy_template.special_effects)
            )
            battle_enemies.append(new_enemy)
        
        # Сбрасываем переменные боя
        battle_time = 0.0
        selected_card_index = None
        battle_result = None
    
    # Переходим на экран боя
    call screen combat_screen
    
    # После боя проверяем результат
    if battle_result == "won":
        jump combat_won
    else:
        jump combat_lost

## ============================================================================
## ЭКРАН БОЕВОЙ СИСТЕМЫ
## ============================================================================

screen combat_screen():
    """
    Главный экран боя
    """
    
    tag combat
    modal True
    
    # Фон
    add "#1a1a2e"
    
    ## Описание битвы (левый верхний угол)
    if current_battle_scenario and current_battle_scenario.description:
        frame:
            xpos 20
            ypos 20
            xsize 400
            padding (15, 15)
            background "#000000CC"
            
            text current_battle_scenario.description size 18 color "#FFFFFF"
    
    ## Враги (верхняя часть экрана)
    hbox:
        xalign 0.5
        ypos 100
        spacing 100
        
        for i, enemy in enumerate(battle_enemies):
            if enemy.is_alive():
                button:
                    xsize 250
                    ysize 300
                    background None
                    action NullAction()
                    hovered SetVariable("hovered_enemy_index", i)
                    unhovered SetVariable("hovered_enemy_index", None)
                    
                    vbox:
                        spacing 10
                        xalign 0.5
                        
                        # Изображение врага (заглушка)
                        frame:
                            xsize 200
                            ysize 200
                            xalign 0.5
                            background "#FF4444"
                            
                            text enemy.name size 24 xalign 0.5 yalign 0.5 color "#FFFFFF"
                        
                        # Имя врага
                        text enemy.name size 20 xalign 0.5 color "#FFD700"
                        
                        # Полоса таймера
                        frame:
                            xsize 200
                            ysize 20
                            xalign 0.5
                            background "#333333"
                            
                            bar:
                                value enemy.current_timer
                                range enemy.timer_duration
                                xsize 200
                                ysize 20
                                # Инвертируем значение для обратного отсчета
                                left_bar Frame("#FF0000", 0, 0)
                                right_bar Frame("#444444", 0, 0)
    
    ## Информация о враге при наведении
    if hovered_enemy_index is not None and hovered_enemy_index < len(battle_enemies):
        $ hovered_enemy = battle_enemies[hovered_enemy_index]
        $ current_action = hovered_enemy.get_current_action()
        
        frame:
            xpos 100
            ypos 450
            xsize 400
            padding (20, 20)
            background "#000000EE"
            
            vbox:
                spacing 10
                
                text "Информация о враге" size 24 color "#FFD700"
                text "Здоровье: [hovered_enemy.current_health] / [hovered_enemy.max_health]" size 18
                text "Броня: [hovered_enemy.armor]" size 18
                text "Таймер: %.1f сек" % hovered_enemy.current_timer size 18
                
                if current_action:
                    text "\nСледующее действие:" size 20 color "#FF6666"
                    text current_action.description size 18
    
    ## Информация об игроке (центр внизу)
    frame:
        xalign 0.5
        ypos 950
        xsize 400
        ysize 100
        padding (20, 20)
        background "#000000CC"
        
        hbox:
            spacing 40
            xalign 0.5
            yalign 0.5
            
            vbox:
                spacing 5
                text "Здоровье" size 18 xalign 0.5
                text "[battle_player.current_health] / [battle_player.max_health]" size 32 xalign 0.5 color "#FF4444"
            
            vbox:
                spacing 5
                text "Броня" size 18 xalign 0.5
                text "[battle_player.armor]" size 32 xalign 0.5 color "#4444FF"
    
    ## Рука карт (внизу)
    hbox:
        xalign 0.5
        ypos 750
        spacing 20
        
        for i, card in enumerate(battle_player.hand):
            button:
                xsize 150
                ysize 200
                background "#2a2a4e" if selected_card_index != i else "#4a4a8e"
                action SetVariable("selected_card_index", i)
                
                vbox:
                    spacing 10
                    xalign 0.5
                    yalign 0.5
                    
                    text card.name size 18 xalign 0.5 color "#FFD700"
                    
                    text "Тип: [card.card_type]" size 14 xalign 0.5
                    text "Значение: [card.base_value]" size 14 xalign 0.5
                    
                    if card.keywords:
                        text "Эффекты:" size 12 xalign 0.5
                        for kw in card.keywords:
                            text kw size 10 xalign 0.5 color "#AAAAAA"
    
    ## Кнопка "Сбросить руку и взять новые карты" (R)
    textbutton "Сбросить (R)":
        xpos 1650
        ypos 750
        xsize 200
        ysize 80
        text_size 18
        action Function(redraw_hand)
        keysym "r"
    
    ## Кнопка "Использовать карту на врага"
    if selected_card_index is not None:
        text "Выберите цель для карты" size 24 xalign 0.5 ypos 700 color "#FFFF00"
        
        # Делаем врагов кликабельными для применения карты
        python:
            for i, enemy in enumerate(battle_enemies):
                if enemy.is_alive():
                    ui.button(clicked=Function(use_card_on_enemy, selected_card_index, i),
                             xpos=760 + i * 350, ypos=100, xsize=250, ysize=300,
                             background=None)
                    ui.close()
    
    ## Таймер - обновляем игру каждые 0.1 секунды
    timer 0.1 repeat True action Function(update_combat)
    
    ## Горячие клавиши для карт
    if len(battle_player.hand) > 0:
        key "1" action SetVariable("selected_card_index", 0)
    if len(battle_player.hand) > 1:
        key "2" action SetVariable("selected_card_index", 1)
    if len(battle_player.hand) > 2:
        key "3" action SetVariable("selected_card_index", 2)
    if len(battle_player.hand) > 3:
        key "4" action SetVariable("selected_card_index", 3)
    if len(battle_player.hand) > 4:
        key "5" action SetVariable("selected_card_index", 4)

## Переменная для наведения на врага
default hovered_enemy_index = None

## ============================================================================
## ФУНКЦИИ БОЕВОЙ ЛОГИКИ
## ============================================================================

init python:
    
    def update_combat(dt=0.1):
        """
        Обновляет состояние боя каждый тик
        """
        global battle_time, battle_result, battle_enemies
        
        if battle_result is not None:
            return  # Бой уже закончен
        
        battle_time += dt
        
        # Обновляем таймеры врагов
        for enemy in battle_enemies:
            if not enemy.is_alive():
                continue
                
            enemy.current_timer -= dt
            
            # Если таймер врага истек - он активируется
            if enemy.current_timer <= 0:
                activate_enemy(enemy)
                enemy.current_timer = enemy.timer_duration
        
        # Проверяем условия победы/поражения
        check_battle_end()
    
    def activate_enemy(enemy):
        """
        Активирует врага (он совершает действие)
        """
        current_action = enemy.get_current_action()
        
        if current_action is None:
            return
        
        enemy.activation_count += 1
        
        if current_action.action_type == "attack":
            # Враг атакует игрока
            damage = battle_player.take_damage(current_action.value)
            renpy.notify(f"{enemy.name} атакует на {current_action.value} урона!")
            
        elif current_action.action_type == "defend":
            # Враг получает броню
            enemy.armor += current_action.value
            renpy.notify(f"{enemy.name} получает {current_action.value} брони!")
        
        # Переходим к следующему действию
        enemy.advance_action()
    
    def use_card_on_enemy(card_index, enemy_index):
        """
        Использует карту из руки на врага
        """
        global selected_card_index
        
        if card_index >= len(battle_player.hand):
            return
        
        if enemy_index >= len(battle_enemies):
            return
        
        card = battle_player.hand[card_index]
        enemy = battle_enemies[enemy_index]
        
        if not enemy.is_alive():
            renpy.notify("Этот враг уже мертв!")
            return
        
        # Увеличиваем таймер врага на 0.5 сек
        enemy.current_timer = min(enemy.current_timer + 0.5, enemy.timer_duration)
        
        # Применяем эффект карты
        if card.card_type == "attack":
            damage = enemy.take_damage(card.base_value)
            renpy.notify(f"Нанесено {card.base_value} урона {enemy.name}!")
            
            # Проверяем, умер ли враг
            if not enemy.is_alive():
                renpy.notify(f"{enemy.name} повержен!")
            
        elif card.card_type == "defense":
            battle_player.gain_armor(card.base_value)
            renpy.notify(f"Получено {card.base_value} брони!")
            
        elif card.card_type == "heal":
            healed = battle_player.heal(card.base_value)
            renpy.notify(f"Восстановлено {healed} здоровья!")
        
        # Применяем вторичные эффекты
        if "activator" in card.keywords:
            activate_enemy(enemy)
            renpy.notify(f"{enemy.name} активирован!")
        
        # Удаляем карту из руки и помещаем в сброс
        battle_player.hand.pop(card_index)
        
        if "removal" not in card.keywords:
            battle_player.discard_pile.append(card)
        
        selected_card_index = None
    
    def redraw_hand():
        """
        Сбрасывает руку и берет новые карты
        """
        # Сбрасываем все карты из руки
        while battle_player.hand:
            card = battle_player.hand.pop()
            battle_player.discard_pile.append(card)
        
        # Берем 3 новые карты
        for i in range(3):
            draw_card()
        
        renpy.notify("Рука обновлена!")
        
        # Блокируем использование карт на 2 секунды
        battle_player.hand_locked = True
        renpy.notify("Карты заблокированы на 2 секунды!")
        # TODO: реализовать разблокировку через 2 секунды
    
    def draw_card():
        """
        Берет одну карту из колоды в руку
        """
        # Если колода пуста, перемешиваем сброс
        if not battle_player.deck:
            if battle_player.discard_pile:
                battle_player.deck = list(battle_player.discard_pile)
                battle_player.discard_pile = []
                import random
                random.shuffle(battle_player.deck)
                renpy.notify("Колода перемешана!")
            else:
                renpy.notify("Нет карт для добора!")
                return
        
        # Берем карту
        if battle_player.deck:
            card = battle_player.deck.pop(0)
            battle_player.hand.append(card)
    
    def check_battle_end():
        """
        Проверяет условия победы/поражения
        """
        global battle_result
        
        # Проверка поражения
        if not battle_player.is_alive():
            battle_result = "lost"
            renpy.hide_screen("combat_screen")
            return
        
        # Проверка победы (стандартная - все враги мертвы)
        all_dead = True
        for enemy in battle_enemies:
            if enemy.is_alive():
                all_dead = False
                break
        
        if all_dead:
            battle_result = "won"
            renpy.hide_screen("combat_screen")
            return
        
        # TODO: Проверка особых условий победы/поражения
