## Этот файл содержит настройки, которые можно изменить для настройки вашей игры

## Основные настройки ##########################################################

## Название игры (отображается в окне и меню)
define config.name = "Card Combat Visual Novel"

## Короткое название для исполняемых файлов
define build.name = "CardCombat"

## Версия игры
define config.version = "1.0.0"

## Включить разработческое меню (можно открыть по Shift+D)
define config.developer = True

## Разрешение экрана
define config.screen_width = 1920
define config.screen_height = 1080

## Файл с иконкой окна (опционально)
# define config.window_icon = "gui/window_icon.png"

## Настройки сохранений #########################################################

## Директория для сохранений
define config.save_directory = "CardCombat-1234567890"

## Настройки отладки ############################################################

## Показывать ошибки в консоли
define config.debug = True
define config.log = "log.txt"

## Настройки GUI ################################################################

## Цвета по умолчанию для текста
define gui.text_color = '#ffffff'
define gui.interface_text_color = '#ffffff'

## Настройки боевой системы #####################################################

## Путь для сохранения пользовательских карт
define persistent.custom_cards = []
## Путь для сохранения пользовательских врагов
define persistent.custom_enemies = []
## Путь для сохранения пользовательских сценариев
define persistent.custom_scenarios = []
