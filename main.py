from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.image import Image
from kivy.graphics import Color, Rectangle
import random


class SchereSteinPapier(App):

    def build(self):
        self.runden = 0
        self.gewonnen = 0
        self.verloren = 0
        self.unentschieden = 0

        self.layout = BoxLayout(
            orientation="vertical",
            padding=15,
            spacing=10
        )

        with self.layout.canvas.before:
            Color(0.1, 0.55, 0.2, 1)
            self.rect = Rectangle(
                pos=self.layout.pos,
                size=self.layout.size
            )

        self.layout.bind(
            pos=self.update_bg,
            size=self.update_bg
        )

        self.titel = Label(
            text="Schere, Stein, Papier",
            font_size="28sp",
            color=(1, 1, 1, 1)
        )
        self.layout.add_widget(self.titel)

        self.ergebnis = Label(
            text="Wähle eine Möglichkeit!",
            font_size="22sp"
        )
        self.layout.add_widget(self.ergebnis)

        bilder = ["Schere.gif", "stein.gif", "papier.gif"]
        namen = ["Schere", "Stein", "Papier"]

        reihe = BoxLayout(
            orientation="horizontal",
            spacing=5
        )

        for name, bild in zip(namen, bilder):
            spalte = BoxLayout(
                orientation="vertical"
            )

            spalte.add_widget(
                Image(source=bild)
            )

            button = Button(
                text=name,
                font_size="20sp"
            )

            button.bind(
                on_press=lambda btn, w=name: self.spielen(w)
            )

            spalte.add_widget(button)
            reihe.add_widget(spalte)

        self.layout.add_widget(reihe)

        self.punkte = Label(
            text=self.punkte_text(),
            font_size="18sp"
        )
        self.layout.add_widget(self.punkte)

        neustart = Button(
            text="Neu starten",
            font_size="20sp"
        )
        neustart.bind(on_press=self.neustart)
        self.layout.add_widget(neustart)

        return self.layout

    def update_bg(self, widget, value):
        self.rect.pos = widget.pos
        self.rect.size = widget.size

    def punkte_text(self):
        return (
            f"Runden: {self.runden}\n"
            f"Gewonnen: {self.gewonnen}\n"
            f"Verloren: {self.verloren}\n"
            f"Unentschieden: {self.unentschieden}"
        )

    def spielen(self, spieler):
        computer = random.choice(
            ["Schere", "Stein", "Papier"]
        )

        self.runden += 1

        if spieler == computer:
            self.unentschieden += 1
            text = "Unentschieden!"

        elif (
            (spieler == "Schere" and computer == "Papier")
            or (spieler == "Stein" and computer == "Schere")
            or (spieler == "Papier" and computer == "Stein")
        ):
            self.gewonnen += 1
            text = "Du hast gewonnen!"

        else:
            self.verloren += 1
            text = "Du hast verloren!"

        self.ergebnis.text = (
            f"Du: {spieler}\n"
            f"Computer: {computer}\n"
            f"{text}"
        )

        self.punkte.text = self.punkte_text()

    def neustart(self, instance):
        self.runden = 0
        self.gewonnen = 0
        self.verloren = 0
        self.unentschieden = 0

        self.ergebnis.text = "Wähle eine Möglichkeit!"
        self.punkte.text = self.punkte_text()


if __name__ == "__main__":
    SchereSteinPapier().run()
