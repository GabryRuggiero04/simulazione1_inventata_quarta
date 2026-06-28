    #NEL COSTRUTTORE DEL MODEL
def __init__(self, model):
    self._allEdges = None
    self._allNodes = None   #oppure  self._allNodesId=None
    self._bestPath = None
    self._allObjectDD = DAO._allObjectDD()
    #SE NEL DD DEVO METTERE QUALCOSA DI CUI MI SERVE L'ID METTO IN IdMap
    self._idMapObjectDD = {}
    for o in self._allObjectDD:
        self._idMapObjectDD[o.id] = o
    #IdMap PER OGGETTI CHE COMPONGONO I NODI
    self._idMap = {}
    for n in self._allNodes:      #SE PRENDO OGGETTO COMPLETO ALTRIMENTI SE PRENDO ID METTO SOLO n
        self._idMap[n.Id] = n
    self._graph = nx.DiGraph() #nx.Graph()
    #SE SERVE FARE ANCHE MAPPA IN CUI REGISTRARE PER OGNI NODO UN PESO CHE POI COSTRUIRà
    #IL PESO TOT DEGLI ARCHI


    def getObjectDD(self):
        return DAO.allObjectDD()

    ###########################################################################
    #COSTRUZIONE DEL GRAFO
    def buildGraph(self, input1, input2, input3):
        self._graph.clear()
        self._allNodesId = DAO.allNodesId(input1)
        #OPPURE
        self._allNodes= DAO.allNodes(input1)
        for n in self._allNodesId:
            self._graph.add_node(self._idArtistMap[n.id])
        self.addEdges(input2,input3)

    def addEdges(self, input2, input3):
        self._allEdges = DAO.allEdges(input2,input3)
    #######################################################################################
    #UNA VOLTA RACCOLTI GLI ARCHI (POSSIBILEMTE INSIEME AL PESO) ESEGUO LE CONDIZIONI DI DIREZIONE
    #E INSERISCO IL PESO PER L'ARCO
        for e in self._allEdges:
            if e[0] in self._allNodesId and e[1] in self._allNodes:
                if e[2] > e[3]:
                    self._graph.add_edge(self._idArtistMap[e[0]], self._idArtistMap[e[1]], weight=e[2] + e[3])
                elif e[2] < e[3]:
                    self._graph.add_edge(self._idArtistMap[e[1]], self._idArtistMap[e[0]], weight=e[3] + e[2])
                else:
                    self._graph.add_edge(self._idArtistMap[e[0]], self._idArtistMap[e[1]], weight=e[2] + e[3])
                    self._graph.add_edge(self._idArtistMap[e[1]], self._idArtistMap[e[0]], weight=e[3] + e[2])

    def getGraph(self):
        return self._graph

    def detailGraph(self):
        return len(self._graph.nodes()), len(self._graph.edges())

    #SE C'è BISOGNO DI CALCOLARE UN TOP IN BADE ALLA SOMMA DEL PESO DEI ARCHI CON VICINI
    def top5(self):
        listaNodoValore = []
        for n in self._graph.nodes():
            peso = 0
            for v in self._graph.neighbors(n):   #OPPURE SUCCESSOR E PREDECESSOR
                peso += self._graph.get_edge_data(n, v)['weight']
            listaNodoValore.append((n, peso))
        listaNodoValore.sort(key=lambda p: p[1], reverse=True)
        return listaNodoValore

    ########################################################################################
    #RICORSIONE

    #IMPOSTAZIONE RICORSIONE
    # -SE HO NODO DI INIZIO LO DO E CHIAMO LA RICORSIONE
    # -SE NON HO NODO SOURCE INIZIO ITERAZIONE QUI E POI CHIAMO
    def getPath(self, nodoInizio, nodoFine, lun):
        self._bestPath=[]
        self._lunPath=lun
        self._bestPeso=0
        self.ricorsione([nodoInizio], nodoFine)
        return self._bestPath, self._bestPeso

#RICORSIONE VERA E PROPRIO
    def ricorsione(self, parziale, nodoFine):
        #CONDIZIONE DI LIMITE DI RICERCA
        if len(parziale)<=self._lunPath and parziale[-1]==nodoFine:
            pesoTot= self.condizioneRicorsione(parziale)
            #SODDISFAZIONE DEI REQUISITI (SUCCESSO) E SALVATAGGIO
            if pesoTot>self._bestPeso:
                self._bestPeso=pesoTot
                self._bestPath = copy.deepcopy(parziale)
#RETURN/ELSE PER QUANDO HO DELLE CONDIZIONI DI FINE CHE QUANDO SI VERIFICANO FERMANO LA RICERCA PER QUEL CAMMINO
#DIRETTAMENTE FOR SE NON HO TERMINI DI FINE DELLA RICERCA MA SOLO CONDIZIONI DI INSERIRMENTO DI CERTI TIPI DI NODI
        else:
            print("qui")
            for n in self._graph.successors(parziale[-1]):
                print(f"Esploro nodo {parziale[-1]}, successori: {list(self._graph.successors(parziale[-1]))}")
                if n not in parziale:
                    parziale.append(n)
                    self.ricorsione(parziale, nodoFine)
                    parziale.pop()

#CONDIZIONE DA INSERIRE NELLA RICORSIONE
    def condizioneRicorsione(self, parziale):
        peso=0
        for i in range(len(parziale)-1):
            valore=self._graph.get_edge_data(parziale[i], parziale[i+1], "weight")
            peso += valore["weight"]
        return peso

