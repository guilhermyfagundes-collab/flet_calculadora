import flet as ft

def main (page: ft.page):
    ft.Conteiner(
        content=ft.column(
            controls=[
                ft.Row(),
                ft.Row(),
                ft.Row(),
                ft.Row(),
                ft.Row(),
            ]
        )
    )

ft.run(main)