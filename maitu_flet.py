import flet as ft
import threading
from ai.engine import AIEngine

def main(page: ft.Page):
    page.title = "Maitu AI"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = "#050a14"
    page.padding = 20

    engine = AIEngine()

    chat_list = ft.ListView(expand=True, spacing=10, auto_scroll=True)

    def add_message(text, is_user):
        color = "#0a1628" if is_user else "#002244"
        border_color = "#0055ff" if is_user else "#00ffcc"
        text_color = "#ffffff" if is_user else "#00ffff"
        alignment = ft.MainAxisAlignment.END if is_user else ft.MainAxisAlignment.START
        
        bubble = ft.Container(
            content=ft.Text(text, color=text_color, size=16),
            bgcolor=color,
            border=ft.Border.all(1, border_color), 
            border_radius=15, padding=12,
            margin=ft.Margin.only(left=50 if is_user else 0, right=0 if is_user else 50)
        )
        chat_list.controls.append(ft.Row([bubble], alignment=alignment))
        page.update()

    input_field = ft.TextField(
        hint_text="Type a message...", expand=True, border_color="#003366",
        focused_border_color="#00d4ff", color="#ffffff",
    )

    def send_message(e):
        user_text = input_field.value.strip()
        if not user_text: return
        input_field.value = ""
        add_message(user_text, is_user=True)
        
        thinking = ft.Text("Maitu is thinking...", color="#888888", italic=True)
        chat_list.controls.append(ft.Row([thinking]))
        page.update()

        def get_response():
            try:
                response = engine.send_message(user_text)
                chat_list.controls.remove(chat_list.controls[-1])
                add_message(response, is_user=False)
                # TEXT TO SPEECH NATIVE TRIGGER
                page.tts_speak(response) 
            except Exception as e:
                chat_list.controls.remove(chat_list.controls[-1])
                add_message(f"Error: {str(e)}", is_user=False)
            page.update()

        threading.Thread(target=get_response).start()

    input_field.on_submit = send_message
    
    send_btn = ft.IconButton(icon=ft.Icons.SEND, icon_color="#00d4ff", icon_size=30, on_click=send_message)
    
    # Microphone Button
    mic_btn = ft.IconButton(
        icon=ft.Icons.MIC, 
        icon_color="#ff5555", 
        icon_size=30, 
        on_click=lambda e: page.tts_speak("Microphone listening is coming in the next update!")
    )

    header = ft.Text("MAITU AI", size=28, weight=ft.FontWeight.BOLD, color="#00d4ff", text_align=ft.TextAlign.CENTER)
    add_message("Hello Alae. I am online. How can I help you today?", is_user=False)

    page.add(
        header,
        ft.Divider(color="#003366"),
        chat_list,
        ft.Row([mic_btn, input_field, send_btn], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)
    )

ft.run(main, view=ft.AppView.WEB_BROWSER)