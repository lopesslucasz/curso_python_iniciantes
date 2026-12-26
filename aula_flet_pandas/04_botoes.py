import flet as ft
def main(page: ft.Page):
    page.title = "Text e TextField"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 30
    page.spacing = 20
    page.bgcolor = ft.Colors.GREY_100
    page.window.width = 900
    page.window.height = 600
    nome = ft.TextField(
                label = "Nome completo",
                hint_text = "Digite seu nome",
                width = 350
    )
    page.add(
        ft.Text(
            "Sistema de vendas",
            size = 30,
            weight = ft.FontWeight.BOLD,
            color = ft.Colors.BLUE
        ),
        nome,
        ft.Button(
            content = "Cadastrar",
            icon = ft.Icons.SAVE
        ),
        ft.FilledButton("Salvar"),
        ft.OutlinedButton("Cancelar"),
        ft.TextButton("Visualizar"),
        ft.IconButton(icon = ft.Icons.DELETE)
    )
ft.run(main)