from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
import random

class SchereSteinPapier(App):

def build(self):
    self.runden = 0
    self.gewonnen = 0
    self.verloren = 0
    self.unentschieden = 0

    self.layout = BoxLayout(
        orientation="vertical",
        padding=20,
        spacing=15
    )

    self.layout.bind(
        size=self.hintergrund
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

    for name in ["Schere", "Stein", "Papier"]:
        button = Button(
            text=name,
            font_size="24sp"
        )
        button.bind(
            on_press=lambda btn, w=name: self.spielen(w)
        )
        self.layout.add_widget(button)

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

def hintergrund(self, widget, size):
    pass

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

if name == "main":
SchereSteinPapier().run()