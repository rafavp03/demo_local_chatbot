import flet as ft
from config.constants import Constants

main_bar = ft.Container(
    bgcolor=ft.Colors.BLUE_400,
    border_radius=ft.border_radius.only(
        bottom_left=20,
        bottom_right=20
    ),
    height=100,
    padding=10,
    width=float('inf'),
    content=ft.Text(
        Constants.APP_NAME,
        size=20,
        color="white",
        text_align=ft.TextAlign.CENTER
    ),
)