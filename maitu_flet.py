import flet as ft
import threading
from ai.engine import AIEngine

def main(page: ft.Page):
    # --- LIGHT THEME & RESPONSIVE SETUP ---
    page.title = "Maitu AI"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.bgcolor = "#F4F7FB" # Very light blue/gray background
    page.padding = 0 # Remove default padding to control it ourselves
    
    # Initialize AI Engine
    engine = AIEngine()

    # --- CHAT AREA ---
    chat_list = ft.ListView(
        expand=True,
        spacing=15,
        auto_scroll=True,
        padding=20 # Padding inside the chat area
    )

    def add_message(text, is_user):
        # UI Design for User vs AI
        if is_user:
            bg_color = "#007BFF" # Modern Blue
            text_color = "#FFFFFF"
            alignment = ft.MainAxisAlignment.END
            border_radius = ft.border_radius.only(top_left=15, top_right=15, bottom_left=15, bottom_right=0)
            margin = ft.margin.only(left=50, right=0)
        else:
            bg_color = "#FFFFFF" # Clean White
            text_color = "#333333"
            alignment = ft.MainAxisAlignment.START
            border_radius = ft.border_radius.only(top_left=15, top_right=15, bottom_left=0, bottom_right=15)
            margin = ft.margin.only(left=0, right=50)

        bubble = ft.Container(
            content=ft.Text(text, color=text_color, size=16, selectable=True),
            bgcolor=bg_color,
            border=ft.border.all(1, "#E0E0E0") if not is_user else None,
            border_radius=border_radius,
            padding=15,
            margin=margin,
            shadow=ft.BoxShadow(blur_radius=5, color="#00000010") if not is_user else None
        )
        
        row = ft.Row([bubble], alignment=alignment)
        chat_list.controls.append(row)
        page.update()

    # --- INPUT AREA ---
    input_field = ft.TextField(
        hint_text="Type a message...",
        expand=True,
        border_radius=25,
        bgcolor="#FFFFFF",
        border_color="#D1D9E6",
        focused_border_color="#007BFF",
        color="#333333",
        content_padding=15
    )

    def send_message(e):
        user_text = input_field.value.strip()
        if not user_text:
            return
        
        input_field.value = ""
        add_message(user_text, is_user=True)
        
        # Add "Thinking..." indicator
        thinking = ft.Text("Maitu is thinking...", color="#888888", italic=True, size=14)
        chat_list.controls.append(ft.Row([thinking]))
        page.update()

        # Run in background thread
        def get_response():
            try:
                response = engine.send_message(user_text)
                chat_list.controls.remove(chat_list.controls[-1]) # Remove thinking text
                add_message(response, is_user=False)
            except Exception as e:
                chat_list.controls.remove(chat_list.controls[-1])
                add_message(f"Error: {str(e)}", is_user=False)
            page.update()

        threading.Thread(target=get_response).start()

    input_field.on_submit = send_message

    send_btn = ft.IconButton(
        icon=ft.Icons.SEND_ROUNDED,
        icon_color="#007BFF",
        icon_size=30,
        on_click=send_message
    )
    
    mic_btn = ft.IconButton(
        icon=ft.Icons.MIC_ROUNDED,
        icon_color="#FF5252",
        icon_size=30,
        on_click=lambda e: add_message("Voice input coming soon!", is_user=False)
    )

    # --- HEADER ---
    header = ft.Container(
        content=ft.Row(
            [
                ft.Text("MAITU AI", size=24, weight=ft.FontWeight.BOLD, color="#007BFF"),
                ft.Icon(ft.Icons.AUTO_AWESOME, color="#FFD700") # Little sparkle
            ],
            alignment=ft.MainAxisAlignment.START
        ),
        bgcolor="#FFFFFF",
        padding=ft.padding.symmetric(horizontal=20, vertical=15),
        shadow=ft.BoxShadow(blur_radius=10, color="#00000010")
    )

    # Add initial message
    add_message("Hello Alae. I am online. How can I help you today?", is_user=False)

    # --- PUTTING IT ALL TOGETHER ---
    page.add(
        header,
        chat_list,
        ft.Container(
            content=ft.Row([mic_btn, input_field, send_btn], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            bgcolor="#FFFFFF",
            padding=10,
            border=ft.border.only(top=1, color="#E0E0E0")
        )
    )

ft.run(main, view=ft.AppView.WEB_BROWSER)
