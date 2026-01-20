## Редактор боевой системы
## Здесь находятся все экраны для создания карт, врагов и сценариев

## ============================================================================
## ГЛАВНОЕ МЕНЮ РЕДАКТОРА
## ============================================================================

screen editor_main():
    """
    Главный экран редактора с 4 вкладками:
    1. Создание карт
    2. Создание врагов
    3. Создание сценариев
    4. Тестовый бой
    """
    
    tag menu
    modal True
    
    frame:
        xalign 0.5
        yalign 0.5
        xsize 1200
        ysize 800
        padding (40, 40)
        
        vbox:
            spacing 20
            
            text "РЕДАКТОР БОЕВОЙ СИСТЕМЫ" size 48 xalign 0.5 color "#FFD700"
            
            text "Выберите режим работы:" size 24 xalign 0.5
            
            null height 40
            
            hbox:
                spacing 40
                xalign 0.5
                
                vbox:
                    spacing 20
                    xsize 500
                    
                    textbutton "Создание карт":
                        xsize 500
                        ysize 80
                        text_size 28
                        action Show("editor_cards")
                        
                    textbutton "Создание врагов":
                        xsize 500
                        ysize 80
                        text_size 28
                        action Show("editor_enemies")
                        
                    textbutton "Создание сценариев":
                        xsize 500
                        ysize 80
                        text_size 28
                        action Show("editor_scenarios")
                        
                    textbutton "Тестовый бой":
                        xsize 500
                        ysize 80
                        text_size 28
                        action Show("editor_test_battle")
            
            null height 40
            
            textbutton "Вернуться в главное меню":
                xalign 0.5
                xsize 400
                ysize 60
                text_size 24
                action Return()

## ============================================================================
## РЕДАКТОР КАРТ
## ============================================================================

screen editor_cards():
    """
    Экран для создания и редактирования карт
    """
    
    tag menu
    modal True
    
    # Переменные для создания новой карты
    default new_card_name = ""
    default new_card_type = "attack"
    default new_card_value = 0
    default selected_keywords = []
    default new_card_description = ""
    
    frame:
        xalign 0.5
        yalign 0.5
        xsize 1600
        ysize 900
        padding (40, 40)
        
        vbox:
            spacing 20
            
            text "РЕДАКТОР КАРТ" size 40 xalign 0.5 color "#FFD700"
            
            hbox:
                spacing 40
                
                ## Левая панель - создание новой карты
                vbox:
                    spacing 15
                    xsize 700
                    
                    text "Создать новую карту:" size 28
                    
                    hbox:
                        spacing 10
                        text "Название:" size 20 yalign 0.5
                        input default new_card_name size 20 length 30 xsize 400 yalign 0.5:
                            value VariableInputValue("new_card_name")
                    
                    hbox:
                        spacing 10
                        text "Тип карты:" size 20 yalign 0.5
                        textbutton "[new_card_type]":
                            xsize 200
                            action Show("select_card_type_popup", new_card_type=new_card_type)
                    
                    hbox:
                        spacing 10
                        text "Значение:" size 20 yalign 0.5
                        
                        textbutton "-":
                            xsize 50
                            action SetScreenVariable("new_card_value", max(0, new_card_value - 1))
                        
                        text "[new_card_value]" size 24 xalign 0.5 xsize 80
                        
                        textbutton "+":
                            xsize 50
                            action SetScreenVariable("new_card_value", new_card_value + 1)
                    
                    text "Вторичные эффекты:" size 20
                    
                    vbox:
                        spacing 5
                        
                        textbutton "{size=18}[x] Активатор (активирует врага){/size}":
                            xsize 600
                            action ToggleSetMembership(selected_keywords, "activator")
                            selected ("activator" in selected_keywords)
                        
                        textbutton "{size=18}[x] Удаление (удаляется после использования){/size}":
                            xsize 600
                            action ToggleSetMembership(selected_keywords, "removal")
                            selected ("removal" in selected_keywords)
                        
                        textbutton "{size=18}[x] Комбо (усиливается от комбо){/size}":
                            xsize 600
                            action ToggleSetMembership(selected_keywords, "combo")
                            selected ("combo" in selected_keywords)
                    
                    hbox:
                        spacing 10
                        text "Описание:" size 20 yalign 0.5
                        input default new_card_description size 18 length 60 xsize 500 yalign 0.5:
                            value VariableInputValue("new_card_description")
                    
                    null height 20
                    
                    textbutton "СОЗДАТЬ КАРТУ":
                        xsize 400
                        ysize 60
                        xalign 0.5
                        text_size 24
                        action Function(add_custom_card, new_card_name, new_card_type, new_card_value, list(selected_keywords), new_card_description)
                
                ## Правая панель - список созданных карт
                vbox:
                    spacing 15
                    xsize 700
                    
                    text "Созданные карты ([len(persistent.custom_cards)]):" size 28
                    
                    viewport:
                        xsize 700
                        ysize 600
                        scrollbars "vertical"
                        mousewheel True
                        
                        vbox:
                            spacing 10
                            
                            for i, card_dict in enumerate(persistent.custom_cards):
                                $ card = Card.from_dict(card_dict)
                                
                                hbox:
                                    spacing 10
                                    
                                    frame:
                                        xsize 600
                                        padding (15, 15)
                                        
                                        vbox:
                                            spacing 5
                                            text "[card.name]" size 22 color "#FFD700"
                                            text "Тип: [card.card_type] | Значение: [card.base_value]" size 18
                                            if card.keywords:
                                                text "Эффекты: [', '.join(card.keywords)]" size 16 color "#AAAAAA"
                                            if card.description:
                                                text "[card.description]" size 16 color "#CCCCCC"
                                    
                                    textbutton "X":
                                        xsize 60
                                        ysize 60
                                        action Function(delete_custom_card, i)
            
            textbutton "Назад":
                xalign 0.5
                xsize 300
                ysize 50
                action Show("editor_main")

## Popup для выбора типа карты
screen select_card_type_popup(new_card_type):
    modal True
    
    frame:
        xalign 0.5
        yalign 0.5
        padding (40, 40)
        
        vbox:
            spacing 15
            
            text "Выберите тип карты:" size 24
            
            textbutton "Атака (attack)":
                xsize 300
                action [SetScreenVariable("new_card_type", "attack", "editor_cards"), Hide("select_card_type_popup")]
            
            textbutton "Защита (defense)":
                xsize 300
                action [SetScreenVariable("new_card_type", "defense", "editor_cards"), Hide("select_card_type_popup")]
            
            textbutton "Лечение (heal)":
                xsize 300
                action [SetScreenVariable("new_card_type", "heal", "editor_cards"), Hide("select_card_type_popup")]
            
            textbutton "Особая (special)":
                xsize 300
                action [SetScreenVariable("new_card_type", "special", "editor_cards"), Hide("select_card_type_popup")]
            
            textbutton "Отмена":
                xsize 300
                action Hide("select_card_type_popup")

## ============================================================================
## РЕДАКТОР ВРАГОВ (заглушка)
## ============================================================================

screen editor_enemies():
    tag menu
    modal True
    
    frame:
        xalign 0.5
        yalign 0.5
        xsize 1000
        ysize 600
        padding (40, 40)
        
        vbox:
            spacing 30
            
            text "РЕДАКТОР ВРАГОВ" size 40 xalign 0.5 color "#FFD700"
            
            text "Эта функция будет реализована в следующей подзадаче." size 24 xalign 0.5
            
            text "Текущие враги: [len(persistent.custom_enemies)]" size 20 xalign 0.5
            
            textbutton "Назад":
                xalign 0.5
                xsize 300
                ysize 60
                action Show("editor_main")

## ============================================================================
## РЕДАКТОР СЦЕНАРИЕВ (заглушка)
## ============================================================================

screen editor_scenarios():
    tag menu
    modal True
    
    frame:
        xalign 0.5
        yalign 0.5
        xsize 1000
        ysize 600
        padding (40, 40)
        
        vbox:
            spacing 30
            
            text "РЕДАКТОР СЦЕНАРИЕВ" size 40 xalign 0.5 color "#FFD700"
            
            text "Эта функция будет реализована в следующей подзадаче." size 24 xalign 0.5
            
            text "Текущие сценарии: [len(persistent.custom_scenarios)]" size 20 xalign 0.5
            
            textbutton "Назад":
                xalign 0.5
                xsize 300
                ysize 60
                action Show("editor_main")

## ============================================================================
## ТЕСТОВЫЙ БОЙ (заглушка)
## ============================================================================

screen editor_test_battle():
    tag menu
    modal True
    
    frame:
        xalign 0.5
        yalign 0.5
        xsize 1000
        ysize 600
        padding (40, 40)
        
        vbox:
            spacing 30
            
            text "ТЕСТОВЫЙ БОЙ" size 40 xalign 0.5 color "#FFD700"
            
            text "Выберите сценарий для тестирования:" size 24 xalign 0.5
            
            viewport:
                xsize 900
                ysize 300
                scrollbars "vertical"
                mousewheel True
                
                vbox:
                    spacing 10
                    
                    for i, scenario_dict in enumerate(persistent.custom_scenarios):
                        $ scenario = BattleScenario.from_dict(scenario_dict)
                        
                        textbutton "[scenario.name]":
                            xsize 850
                            ysize 60
                            text_size 22
                            action [Hide("editor_test_battle"), Function(start_battle, scenario)]
            
            textbutton "Назад":
                xalign 0.5
                xsize 300
                ysize 60
                action Show("editor_main")

## ============================================================================
## ФУНКЦИИ ДЛЯ РАБОТЫ С РЕДАКТОРОМ
## ============================================================================

init python:
    
    def add_custom_card(name, card_type, value, keywords, description):
        """Добавляет новую пользовательскую карту"""
        if not name:
            renpy.notify("Введите название карты!")
            return
            
        new_card = Card(name, card_type, value, keywords, None, description)
        persistent.custom_cards.append(new_card.to_dict())
        renpy.save_persistent()
        renpy.notify(f"Карта '{name}' создана!")
        
    def delete_custom_card(index):
        """Удаляет пользовательскую карту"""
        if 0 <= index < len(persistent.custom_cards):
            card_name = persistent.custom_cards[index]["name"]
            del persistent.custom_cards[index]
            renpy.save_persistent()
            renpy.notify(f"Карта '{card_name}' удалена!")
            
    def start_battle(scenario):
        """Запускает бой с выбранным сценарием"""
        # Сохраняем сценарий в store для доступа из боя
        store.current_battle_scenario = scenario
        renpy.jump("combat_start")
