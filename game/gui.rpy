## Настройки GUI (графического интерфейса)

## Инициализация GUI
init offset = -2

## Цвета
define gui.accent_color = '#0099ff'
define gui.idle_color = '#888888'
define gui.hover_color = '#66c8ff'
define gui.selected_color = '#ffffff'
define gui.insensitive_color = '#444444'

define gui.text_color = '#ffffff'
define gui.interface_text_color = '#ffffff'

## Настройки кнопок
define gui.button_width = None
define gui.button_height = None

define gui.button_borders = Borders(6, 6, 6, 6)

define gui.button_text_font = "DejaVuSans.ttf"
define gui.button_text_size = 24
define gui.button_text_idle_color = gui.idle_color
define gui.button_text_hover_color = gui.hover_color
define gui.button_text_selected_color = gui.selected_color
define gui.button_text_insensitive_color = gui.insensitive_color

## Фоны для кнопок
init python:
    gui.button_text_outlines = [(2, "#000000", 0, 0)]

style button:
    properties gui.button_properties("button")
    
style button_text is gui_text:
    properties gui.button_text_properties("button")
    yalign 0.5

## Стили для различных элементов
style frame:
    background "#000000AA"
    padding (15, 15)

style input:
    color "#FFFFFF"
    size 20

style bar:
    ysize 20
    left_bar Frame("#00FF00", 0, 0)
    right_bar Frame("#FF0000", 0, 0)
