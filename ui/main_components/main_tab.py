import flet as ft
from ui.main_components.content_area import content_area
from ui.llm_chat_screen.views.llm_chat_view import llm_chat_view

def load_tab(index: int):
    if index == 0:  # Perfil
        content_area.content = ft.Text("Pantalla de perfil")

    elif index == 1:  # Mis chats
        content_area.content = llm_chat_view

    elif index == 2:  # Mi uni
        content_area.content = ft.Text("Pantalla de la universidad")

    content_area.update()

def change_tab(e):
    load_tab(e.control.selected_index)

main_tab = ft.Row(
    controls=[
        ft.Tabs(
            selected_index=0,
            on_change=change_tab,
            divider_height=0,
            tabs=[
                ft.Tab(text="Perfil", icon="person_rounded"),
                ft.Tab(text="Mis chats", icon="wechat_rounded"),
                ft.Tab(text="Mi uni", icon="diversity_3_rounded"),
            ]
        )
    ],
    alignment=ft.MainAxisAlignment.CENTER,
)
