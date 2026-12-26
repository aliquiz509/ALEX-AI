
import os

from kivy.app import App
from kivy.clock import Clock
from kivy.metrics import dp
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView

from core.brain import AlexBrain
from memory.database import AlexMemory


class AlexAIApp(App):

    def build(self):
        self.title = "ALEX AI"
        Window.clearcolor = (0.035, 0.055, 0.10, 1)

        self.brain = AlexBrain()

        # Memwa rete nan espas prive aplikasyon Android la.
        db_path = os.path.join(
            self.user_data_dir,
            "alex_memory.db"
        )
        self.memory = AlexMemory(db_path=db_path)

        root = BoxLayout(
            orientation="vertical",
            padding=dp(12),
            spacing=dp(10)
        )

        # HEADER
        header = BoxLayout(
            size_hint_y=None,
            height=dp(65),
            padding=dp(10),
            spacing=dp(10)
        )

        logo = Label(
            text="[b]A[/b]",
            markup=True,
            font_size=dp(30),
            color=(0.1, 0.65, 1, 1),
            size_hint_x=None,
            width=dp(48)
        )

        title_box = BoxLayout(
            orientation="vertical",
            spacing=dp(2)
        )

        title = Label(
            text="[b]ALEX AI[/b]",
            markup=True,
            font_size=dp(21),
            color=(1, 1, 1, 1),
            halign="left",
            valign="middle"
        )
        title.bind(size=title.setter("text_size"))

        subtitle = Label(
            text="YOUR OWN INTELLIGENCE",
            font_size=dp(10),
            color=(0.45, 0.65, 0.85, 1),
            halign="left",
            valign="middle"
        )
        subtitle.bind(size=subtitle.setter("text_size"))

        title_box.add_widget(title)
        title_box.add_widget(subtitle)

        header.add_widget(logo)
        header.add_widget(title_box)

        root.add_widget(header)

        # CHAT AREA
        self.chat = BoxLayout(
            orientation="vertical",
            spacing=dp(12),
            padding=dp(8),
            size_hint_y=None
        )
        self.chat.bind(
            minimum_height=self.chat.setter("height")
        )

        self.scroll = ScrollView(
            do_scroll_x=False,
            bar_width=dp(3)
        )
        self.scroll.add_widget(self.chat)

        root.add_widget(self.scroll)

        # MESSAGE INPUT
        composer = BoxLayout(
            size_hint_y=None,
            height=dp(58),
            spacing=dp(8)
        )

        self.message_input = TextInput(
            hint_text="Ekri yon mesaj...",
            multiline=False,
            font_size=dp(15),
            foreground_color=(1, 1, 1, 1),
            hint_text_color=(0.6, 0.65, 0.75, 1),
            background_color=(0.10, 0.14, 0.22, 1),
            cursor_color=(0.1, 0.65, 1, 1),
            padding=[dp(12), dp(17)],
            size_hint_x=0.80
        )

        self.message_input.bind(
            on_text_validate=self.send_message
        )

        send_button = Button(
            text="VOYE",
            font_size=dp(13),
            bold=True,
            color=(1, 1, 1, 1),
            background_normal="",
            background_color=(0.05, 0.40, 0.85, 1),
            size_hint_x=0.20
        )

        send_button.bind(
            on_release=self.send_message
        )

        composer.add_widget(self.message_input)
        composer.add_widget(send_button)

        root.add_widget(composer)

        # FOOTER
        footer = Label(
            text="ALEX AI v0.2  •  LOCAL INTELLIGENCE",
            size_hint_y=None,
            height=dp(22),
            font_size=dp(9),
            color=(0.4, 0.5, 0.65, 1)
        )

        root.add_widget(footer)

        # MESAJ BYENVENI
        self.add_message(
            "ALEX AI",
            "Bonjou! Mwen se ALEX AI. Kijan mwen ka ede w?",
            False
        )

        # RESTORE HISTORY
        old_messages = self.memory.history(30)

        for user, answer, date in reversed(old_messages):
            self.add_message("OU", user, True)
            self.add_message("ALEX AI", answer, False)

        return root

    def add_message(self, sender, message, is_user):

        color = (
            (0.08, 0.30, 0.58, 1)
            if is_user
            else (0.10, 0.14, 0.23, 1)
        )

        bubble = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            padding=[dp(12), dp(9)],
            spacing=dp(5)
        )

        bubble.canvas.before.clear()

        from kivy.graphics import Color, RoundedRectangle

        with bubble.canvas.before:
            Color(*color)
            bubble.background = RoundedRectangle(
                pos=bubble.pos,
                size=bubble.size,
                radius=[dp(12)]
            )

        bubble.bind(
            pos=lambda instance, value:
                setattr(instance.background, "pos", value),
            size=lambda instance, value:
                setattr(instance.background, "size", value)
        )

        name = Label(
            text=sender,
            size_hint_y=None,
            height=dp(20),
            font_size=dp(11),
            bold=True,
            color=(0.35, 0.75, 1, 1),
            halign="left",
            valign="middle"
        )
        name.bind(size=name.setter("text_size"))

        body = Label(
            text=message,
            size_hint_y=None,
            font_size=dp(15),
            color=(1, 1, 1, 1),
            halign="left",
            valign="middle",
            text_size=(Window.width - dp(65), None)
        )

        def update_body(instance, texture_size):
            instance.height = max(
                dp(25),
                texture_size[1] + dp(5)
            )

        body.bind(texture_size=update_body)
        body.bind(
                height=lambda instance, value:
                    setattr(bubble, "height", dp(55) + value)
            )
        bubble.add_widget(name)
        bubble.add_widget(body)

        bubble.height = dp(55) + body.height
        self.chat.add_widget(bubble)

        Clock.schedule_once(
            lambda dt: setattr(self.scroll, "scroll_y", 0),
            0.1
        )

    def send_message(self, instance):

        message = self.message_input.text.strip()

        if not message:
            return

        self.message_input.text = ""

        self.add_message("OU", message, True)

        response = self.brain.think(message)

        self.add_message("ALEX AI", response, False)

        self.memory.save(message, response)

    def on_stop(self):
        if hasattr(self, "memory"):
            self.memory.close()


if __name__ == "__main__":
    AlexAIApp().run()

