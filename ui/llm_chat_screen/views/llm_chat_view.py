import flet as ft
from config.settings import page_settings

from services.llm.ollama_settings import query_llama_local

chat_area = ft.Container(
    bgcolor=ft.Colors.LIGHT_BLUE_50,
    padding=10,
    height=400,
    width=float('inf'),
    border_radius=10,
    content=ft.Column(
        [],
        scroll="auto",
        auto_scroll=True
    )
)

input_box = ft.TextField(
    helper_text=None,
    multiline=True,
    min_lines=1,
    width=250,
    text_align=ft.TextAlign.LEFT,
)

def update_context(context, manager):
    manager.context_tracker.append(context)

def send_message(e, chat_area, input_box):
    # Mensaje del usuario
    user_message = input_box.value
    chat_area.content.controls.append(chat_bubble(user_message))
    input_box.value = ""
    input_box.update()
    chat_area.update()

    update_context(user_message, page_settings.manager)

    print(page_settings.manager.context_tracker) # DEBUG

    # Burbuja vacía para la respuesta del asistente
    assistant_bubble = chat_bubble(". . .", user=False)
    chat_area.content.controls.append(assistant_bubble)
    chat_area.update()

    # Respuesta del asistente en tiempo real
    response_text = ""
    for chunk in query_llama_local(user_message, ):
        print(chunk) # DEBUG
        response_text += chunk
        assistant_bubble.controls[0].controls[0].content.value = response_text
        assistant_bubble.update()
        chat_area.update()

    update_context(response_text, page_settings.manager)

def chat_bubble(text, user=True):
    return ft.Row(
        alignment=ft.MainAxisAlignment.END if user else ft.MainAxisAlignment.START,
        controls=[
            ft.Row(
                controls=[
                    ft.Container(
                        bgcolor=ft.Colors.WHITE if user else ft.Colors.BLUE_100,
                        padding=7.5,
                        border_radius=10,
                        content=ft.Text(
                            text,
                            selectable=True,
                            max_lines=None,
                        ),
                    )
                ],
                expand=False,
                alignment=ft.MainAxisAlignment.END if user else ft.MainAxisAlignment.START,
                width=260,  # max_width for the bubble
                wrap=True  # allows text to wrap within the bubble
            )
        ],
    )

llm_chat_view = ft.Column(
    controls=[
        chat_area,
        ft.Row(
            controls=[
                input_box,
                ft.IconButton(
                    ft.Icons.SEND,
                    on_click=lambda e: send_message(
                        e,
                        chat_area,
                        input_box
                    )
                )
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN
        )
    ]
)