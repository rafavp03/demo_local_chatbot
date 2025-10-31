import flet as ft
from config.settings import page_settings
from config.constants import Constants
from ui.main_components import main_bar, main_tab, content_area

def main(page: ft.Page):

    page_settings.app = page

    # emulator settings
    page.title = Constants.APP_NAME
    page.vertical_alignment = ft.MainAxisAlignment.START

    if not page_settings.mobile:
        page.window.width = 375
        page.window.height = 812
        page.window.resizable = False
        page.update()

    # page settings
    page.padding = 0
    page.spacing = 0

    page.add(
        ft.SafeArea(
            content=ft.Container(
                content=ft.Column(
                    [
                        main_bar.main_bar,
                        main_tab.main_tab,
                        content_area.content_area
                    ]
                )
            )
        )
    )

if __name__ == "__main__":
    ft.app(target=main)