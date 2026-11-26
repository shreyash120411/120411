
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.core.window import Window

class MyFirstApp(App):

    def build(self):

        Window.clearcolor = (0.12, 0.12, 0.22, 1)

        layout = BoxLayout(
            orientation="vertical",
            padding=30,
            spacing=20
        )

        title = Label(
            text="Welcome to My App!",
            font_size=28,
            bold=True
        )

        name = Label(
            text="My name is Shreyash",
            font_size=22
        )

        message = Label(
            text="This is my first mobile app!",
            font_size=18
        )

        button = Button(
            text="Click Me!",
            font_size=20,
            size_hint=(1, 0.3),
            background_color=(0.4, 0.2, 0.9, 1)
        )

        button.bind(on_press=self.say_hello)

        layout.add_widget(title)
        layout.add_widget(name)
        layout.add_widget(message)
        layout.add_widget(button)

        return layout

    def say_hello(self, instance):
        instance.text = "Hello! Thanks for visiting!"

MyFirstApp().run()
