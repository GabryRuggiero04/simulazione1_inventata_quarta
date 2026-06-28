import datetime

import flet as ft


class Controller:
    def __init__(self, view, model):
        # the view, with the graphical elements of the UI
        self._genereValue = None
        self._view = view
        # the model, which implements the logic of the program and holds the data
        self._model = model

    def fillDDGenere(self):
        allGeneri= self._model.getAllGenere()
        for g in allGeneri:
            self._view._ddGenere.options.append(
                ft.dropdown.Option(data=g,
                                   text=g.Name,
                                   on_click=self.choiceGenere)
            )

    def choiceGenere(self, e):
        self._genereValue = e.control.data
        return self._genereValue

    def handleCreaGrafo(self, e):
        self._view.txt_result.controls.clear()
        if self._view._ddGenere.value is None:
            self._view.create_alert("Scegliere una nazione")
            return
        genere = self._genereValue
        dataStart = self._view._dp1.value
        dataEnd = self._view._dp2.value
        if (dataStart is None):
            self._view.create_alert("Scegliere data inizio!!")
            return
        if (dataEnd is None):
            self._view.create_alert("Scegliere data fine!!")
            return
        if dataStart > dataEnd:
            self._view.create_alert("La data di inizio deve precedere la data di fine!!")
            return
        self._view.txt_result.controls.append(
            ft.Text("Date selezionate: ", color="green")
        )
        self._view.txt_result.controls.append(
            ft.Text(f"Start: {dataStart.date()}")
        )
        self._view.txt_result.controls.append(
            ft.Text(f"End: {dataEnd.date()}")
        )
        self._model.buildGraph(genere.GenreId, dataStart, dataEnd)
        grafo = self._model.getGraph()
        if len(grafo.nodes()) < 1:
            self._view.txt_result.controls.append(
                ft.Text(f"Grafo vuoto o creato in modo errato", color="red")
            )
            self._view.update_page()
            return
        self._view.txt_result.controls.append(
            ft.Text("Grafo creato correttamente", color="green")
        )
        numNodes, numEdges = self._model.detailGraph()
        self._view.txt_result.controls.append(
            ft.Text(f"Numero nodi: {numNodes}")
        )
        self._view.txt_result.controls.append(
            ft.Text(f"Numero archi: {numEdges}")
        )
        listaNodoValore = list(self._model.top5())
        self._view.txt_result.controls.append(
            ft.Text("I 5 prodotti più venduti sono: ", color="green")
        )
        listaNodoValore.sort(key=lambda x: x[1], reverse=True)
        top = 5
        if len(listaNodoValore) < top:
            top = len(listaNodoValore)
        for i in range(0, top):
            self._view.txt_result.controls.append(
                ft.Text(f"{listaNodoValore[i][0]} con peso: {listaNodoValore[i][1]}")
            )
        self._view.update_page()

    def handleCammino(self,e):
        pass

    def setDates(self):
        first, last = self._model.getDateRange()

        self._view._dp1.first_date = datetime.date(first.year, first.month, first.day)
        self._view._dp1.last_date = datetime.date(last.year, last.month, last.day)
        self._view._dp1.current_date = datetime.date(first.year, first.month, first.day)

        self._view._dp2.first_date = datetime.date(first.year, first.month, first.day)
        self._view._dp2.last_date = datetime.date(last.year, last.month, last.day)
        self._view._dp2.current_date = datetime.date(last.year, last.month, last.day)