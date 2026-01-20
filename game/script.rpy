## Главный файл игры - Card Combat Visual Novel
## Этот файл является точкой входа в игру

## Инициализация игры
init python:
    # Здесь будет код инициализации
    pass

## Начало игры - метка, с которой начинается игра при нажатии "Начать игру"
label start:
    
    scene bg black
    
    "Добро пожаловать в Card Combat Visual Novel!"
    "Это демонстрационная визуальная новелла с системой карточных боев."
    
    menu:
        "Что вы хотите сделать?"
        
        "Начать тестовый бой":
            call test_combat_scenario
            
        "Перейти в редактор":
            call screen editor_main
            
        "Выйти":
            return
    
    return

## Тестовый сценарий боя (будет реализован позже)
label test_combat_scenario:
    "Тестовый бой еще не реализован."
    "Он будет доступен после создания боевой системы."
    jump start

## Заглушка для конца боя
label combat_won:
    "Вы победили!"
    jump start

label combat_lost:
    "Вы проиграли!"
    jump start
