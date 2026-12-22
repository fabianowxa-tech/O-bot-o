
from kivy.app import App
from kivy.core.audio import SoundLoader
from kivy.core.window import Window
from kivy.uix.widget import Widget
from kivy.graphics import Color, Ellipse, Triangle
from kivy.animation import Animation
from kivy.uix.behaviors import ButtonBehavior

Window.clearcolor = (12/255, 12/255, 12/255, 1)

class Botao(ButtonBehavior, Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.scale = 1
        self.som = SoundLoader.load("som.mp3")

        if self.som:
            self.som.volume = 0.8

        self.bind(pos=self.desenhar, size=self.desenhar)
        self.desenhar()

    def desenhar(self, *args):
        self.canvas.clear()

        with self.canvas:
            cx, cy = self.center
            raio = min(self.width, self.height) * 0.19
            raio = min(raio, 125) * self.scale

            Color(30/255, 200/255, 80/255, 1)
            Ellipse(pos=(cx-raio, cy-raio),
                    size=(raio*2, raio*2))

            Color(1, 1, 1, 1)
            Triangle(points=[
                cx-raio*0.30, cy-raio*0.48,
                cx-raio*0.30, cy+raio*0.48,
                cx+raio*0.48, cy
            ])

    def on_press(self):
        Animation.cancel_all(self)
        Animation(scale=0.88, duration=0.08).start(self)

        if self.som:
            self.som.stop()
            self.som.play()

    def on_release(self):
        Animation(scale=1, duration=0.12).start(self)

class BotaoApp(App):
    def build(self):
        return Botao()

if __name__ == "__main__":
    BotaoApp().run()
