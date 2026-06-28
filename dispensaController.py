#NEL CONTROLLER:
    def fillDDGenere(self):
        allObject = self._model.getObjectListDD()
        for o in allObject:
            self._view._campoDDView.options.append(
                ft.dropdown.Option(data=o,
                                   text=o.Name,
                                   key=o.id,
                                   on_click=self.choiceObject)
            )

    def choiceObject(self, e):
        self._ObjectSelectedValue = e.control.data
        return self._ObjectSelectedValue


def handleCreaGrafo(self, e):
    self._view.txt_result.controls.clear()
    #####################################################################
    #PRENDO VALORE E FACCIO VERIFICHE DROPDOWN
    if self._view._campoDDView.value is None:
        self._view.create_alert("Selezionare da menù a tendina")
        return
    genere = self._ObjectSelectedValue
    ####################################################################
    #PRENDO E FACCIO VERIFICHE DI DATE PICKER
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
    #######################################################################
    #COSTRUISCO GRAFO E FACCIO VERIFICHE, LO PRENDO DAL MODEL E FFACCIO VERIFICHE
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
   ###################################################################################
    #PRENDO DETTAGLI E LI STAMPO
    numNodes, numEdges = self._model.detailGraph()
    self._view.txt_result.controls.append(
        ft.Text(f"Numero nodi: {numNodes}")
    )
    self._view.txt_result.controls.append(
        ft.Text(f"Numero archi: {numEdges}")
    )
    ##################################################################################
    #SE C'E' TOP DA RESTITUIRE
    listaNodoValore = list(self._model.top5())
    self._view.txt_result.controls.append(
        ft.Text("I 5 prodotti : ", color="green")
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


def handleCercaCammino(self,e):
    self._view.txt_result.controls.clear()
    nodoInizio = self._Object1SelectedValue
    nodoFine = self._Object2SelectedValue
    if self._view._campoDDview1.value is None:
        self._view.create_alert("Scegliere partenza!!")
        return
    if self._view._campoDDview2.value is None:
        self._view.create_alert("Scegliere arrivo!!")
        return
    #########################################################################
    #PRENDO VALORE TEXT FIELD E FACCIO CONTROLLI
    lun = self._view.campoTextView.value
    if lun== "":
        self._view.create_alert("Inserire valore nel text field!!")
        return
    try:
        lunInt = int(lun)
    except ValueError:
        self._view.create_alert("Inserire un valore intero!!")
        return
    if lunInt < 0:
        self._view.create_alert("Inserire un valore positivo!!")
        return
    ##########################################################################
    #CONTROLLO E RESTITUISCO CIò CHE VIENE FORNITO DALLA RICORSIONE
    bestPath= self._model.getPath(nodoInizio, nodoFine, lunInt)
    if len(bestPath)==0:
        self._view.txt_result.controls.append(
            ft.Text("nessun cammino esistente con questi input", color="red")
        )
        self._view.update_page()
        return
    self._view.txt_result.controls.append(
        ft.Text(f"Cammino trovato: ", color="green")
    )
    for n in bestPath:
        self._view.txt_result.controls.append(
            ft.Text(n)
        )
    self._view.update_page()



