
from kivy.app import App
from kivy.core.audio import SoundLoader
from kivy.core.window import Window
from kivy.uix.widget import Widget
from kivy.graphics import Color, Ellipse, Triangle
from kivy.properties import NumericProperty
from kivy.animation import Animation
from kivy.config import Config

Config.set("graphics", "fullscreen", "auto")
Window.clearcolor = (12/255, 12/255, 12/255, 1)

class Botao(Widget):
    escala = NumericProperty(1.0)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.som = SoundLoader.load("som.mp3")

        if self.som:
            self.som.volume = 0.8

        self.bind(
            pos=self.desenhar,
            size=self.desenhar,
            escala=self.desenhar
        )

        self.desenhar()

    def desenhar(self, *args):
        self.canvas.clear()

        with self.canvas:
            cx, cy = self.center
            raio = min(self.width, self.height) * 0.19
            raio = min(raio, 125) * self.escala

            Color(30/255, 200/255, 80/255, 1)
            Ellipse(
                pos=(cx-raio, cy-raio),
                size=(raio*2, raio*2)
            )

            Color(1, 1, 1, 1)
            Triangle(points=[
                cx-raio*0.30, cy-raio*0.48,
                cx-raio*0.30, cy+raio*0.48,
                cx+raio*0.48, cy
            ])

    def on_touch_down(self, touch):
        cx, cy = self.center
        raio = min(self.width, self.height) * 0.19
        raio = min(raio, 125)

        dx = touch.x - cx
        dy = touch.y - cy

        if dx*dx + dy*dy <= raio*raio:
            Animation.cancel_all(self, "escala")
            Animation(escala=0.88, duration=0.08).start(self)

            if self.som:
                self.som.stop()
                self.som.play()

            return True

        return super().on_touch_down(touch)

    def on_touch_up(self, touch):
        Animation.cancel_all(self, "escala")
        Animation(escala=1.0, duration=0.12).start(self)
        return super().on_touch_up(touch)

class BotaoApp(App):
    def build(self):
        return Botao()

if __name__ == "__main__":
    BotaoApp().run()
