import flet as ft
def main(page: ft.Page):
    page.title = "Configurações da página"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 30
    page.spacing = 20
    page.bgcolor = ft.Colors.GREY_100
    page.window.width = 900
    page.window.height = 600
    page.add(
        ft.Text("Aprendendo Flet", size = 30,
                weight = ft.FontWeight.BOLD,
                color = ft.Colors.BLUE),
        ft.Text(
            "Desenvolvimento de interfaces com Python"
        )
    )
ft.run(main)