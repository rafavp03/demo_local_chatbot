import asyncio
import flet as ft

def ball_widget():
    return ft.Container(
        width=20,
        height=20,
        bgcolor=ft.Colors.GREY,
        border_radius=10,
        animate_opacity=300,
    )

async def animate_opacity(ball):
    while True:
        ball.opacity = 0 if ball.opacity == 1 else 1
        ball.update()
        await asyncio.sleep(0.5)
