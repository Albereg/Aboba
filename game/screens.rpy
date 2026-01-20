## Экраны интерфейса игры

## ============================================================================
## ГЛАВНОЕ МЕНЮ
## ============================================================================

screen main_menu():
    """
    Главное меню игры
    """
    
    tag menu
    
    style_prefix "main_menu"
    
    add "#16213e"  # Темно-синий фон
    
    frame:
        xalign 0.5
        yalign 0.5
        xsize 600
        ysize 700
        background "#0f3460"
        padding (50, 50)
        
        vbox:
            spacing 30
            xalign 0.5
            
            text "CARD COMBAT" size 60 xalign 0.5 color "#e94560" bold True
            text "Visual Novel" size 30 xalign 0.5 color "#e94560"
            
            null height 40
            
            textbutton "Начать игру":
                xsize 500
                ysize 70
                text_size 28
                action Start()
                
            textbutton "Редактор":
                xsize 500
                ysize 70
                text_size 28
                action Show("editor_main")
                
            textbutton "Настройки":
                xsize 500
                ysize 70
                text_size 28
                action ShowMenu("preferences")
                
            textbutton "Выход":
                xsize 500
                ysize 70
                text_size 28
                action Quit(confirm=True)

style main_menu_frame:
    background "#0f3460"

style main_menu_text:
    color "#ffffff"

style main_menu_button:
    background "#533483"
    hover_background "#e94560"
    xalign 0.5

style main_menu_button_text:
    color "#ffffff"
    hover_color "#ffffff"
    size 24
    xalign 0.5
    yalign 0.5

## ============================================================================
## ЭКРАН НАСТРОЕК
## ============================================================================

screen preferences():
    """
    Экран настроек
    """
    
    tag menu
    
    add "#16213e"
    
    frame:
        xalign 0.5
        yalign 0.5
        xsize 1000
        ysize 800
        padding (50, 50)
        
        vbox:
            spacing 30
            
            text "НАСТРОЙКИ" size 48 xalign 0.5 color "#FFD700"
            
            null height 40
            
            hbox:
                spacing 40
                xalign 0.5
                
                vbox:
                    spacing 20
                    
                    text "Громкость музыки:" size 24
                    bar:
                        value Preference("music volume")
                        xsize 400
                        ysize 30
                    
                    text "Громкость звуков:" size 24
                    bar:
                        value Preference("sound volume")
                        xsize 400
                        ysize 30
                    
                    text "Режим окна:" size 24
                    textbutton "Полный экран":
                        action Preference("display", "fullscreen")
                    textbutton "Оконный режим":
                        action Preference("display", "window")
            
            null height 40
            
            textbutton "Вернуться":
                xsize 300
                ysize 60
                xalign 0.5
                action Return()

## ============================================================================
## ЭКРАН УВЕДОМЛЕНИЙ
## ============================================================================

screen notify(message):
    """
    Показывает уведомление в правом верхнем углу
    """
    
    zorder 100
    
    frame:
        xalign 1.0
        yalign 0.0
        xpos -20
        ypos 20
        padding (20, 20)
        background "#000000DD"
        
        text message size 20 color "#FFFFFF"
    
    timer 3.0 action Hide("notify")

## ============================================================================
## ПРОСТОЙ ЧЕРНЫЙ ФОН
## ============================================================================

image bg black = "#000000"
