import flet as ft

from model.nerc import Nerc


class Controller:
    def __init__(self, view, model):
        # the view, with the graphical elements of the UI
        self._view = view
        # the model, which implements the logic of the program and holds the data
        self._model = model
        self._idMap = {}
        self.fillIDMap()

        self._nerc = None
        self._X = None
        self._Y = None

    def handleWorstCase(self, e):
        # FACCIAMO I CONTROLLI SU I DATI DI INPITE DELL'UTENTE
        nercvalue = self._view._ddNerc.value
        print(nercvalue)
        if nercvalue is None:
            self._view.create_alert("selezionare un NERC")
            self._view.update_page()
            return
        self._nerc = self._idMap[nercvalue]

        years = self._view._txtYears.value
        print(f"ecco il valore degli anni: {years}")
        if years == "":
            self._view.create_alert("indicare il numero massimo di anni")
            self._view.update_page()
            return

        # controllo che gli anni siano indicati in numero
        try:
            self._X = int(years)
        except ValueError:
            self._view._txtOut.controls.clear()
            self._view._txtOut.controls.append(
                ft.Text("Il numero di anni inserito deve esser numerico", color="red"))
            self._view.update_page()
            return

        hours = self._view._txtHours.value
        print(f"ecco il valore delle ore: {hours}")
        if hours == "":
            self._view.create_alert("indicare il numero max di ore")
            self._view.update_page()
            return

        try:
            self._Y = int(hours)
        except ValueError:
            self._view._txtOut.controls.clear()
            self._view._txtOut.controls.append(
                ft.Text("Il numero di ore inserito deve esser numerico", color="red"))
            self._view.update_page()
            return

        # una volta che abbiamo ricavato i valori dell'utente e
        # che ci siamo assiucrati essere validi possiamo chiaramare la funzione del model
        sol_migliore, custumers = self._model.worstCase(self._nerc, self._X, self._Y)

        self._view._txtOut.controls.clear()
        self._view._txtOut.controls.append(
            ft.Text(f"tot peolpe affected {custumers}")
        )
        for e in sol_migliore:
            self._view._txtOut.controls.append(
                ft.Text(e)
            )
        self._view.update_page()



    def fillDD(self):
        nercList = self._model.listNerc

        for n in nercList:
            self._view._ddNerc.options.append(ft.dropdown.Option(n))
        self._view.update_page()

    def fillIDMap(self):
        values = self._model.listNerc
        for v in values:
            self._idMap[v.value] = v
