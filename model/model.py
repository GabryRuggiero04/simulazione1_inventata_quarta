import networkx as nx

from database.DAO import DAO


class Model:
    def __init__(self):
        self._possibleEdges = None
        self._pesoMin = None
        self._bestLengthPath = None
        self._bestPath = None
        self._allArtists = DAO.allArtists()
        self._idArtistMap = {}
        for a in self._allArtists:
            self._idArtistMap[a.ArtistId] = a
        self._allNodesId = None
        self._graph = nx.DiGraph()

    def getDateRange(self):
        return DAO.getDateRange()
    def getAllGenere(self):
        return DAO.allGenre()

    def buildGraph(self, genere, data1, data2):
        self._graph.clear()
        self._allNodesId = DAO.allNodesId(data1, data2)
        for n in self._allNodesId:
            self._graph.add_node(self._idArtistMap[n])
        self.addEdges(genere)

    def addEdges(self, genre):
        self._possibleEdges = DAO.allPossibleEdges(genre)
        for e in self._possibleEdges:
            if e[0] in self._allNodesId and e[1] in self._allNodesId:
                if e[2] > e[3]:
                    self._graph.add_edge(self._idArtistMap[e[0]], self._idArtistMap[e[1]], weight=e[2] - e[3])
                elif e[2] < e[3]:
                    self._graph.add_edge(self._idArtistMap[e[1]], self._idArtistMap[e[0]], weight=e[3] - e[2])
                else:
                    self._graph.add_edge(self._idArtistMap[e[0]], self._idArtistMap[e[1]], weight=e[2] - e[3])
                    self._graph.add_edge(self._idArtistMap[e[1]], self._idArtistMap[e[0]], weight=e[3] - e[2])

    def top5(self):
        listaNodoPesotot=[]
        for n in self._graph.nodes():
            valore=0
            for s in self._graph.successors(n):
                peso = self._graph.get_edge_data(n, s, "weight")
                valore += peso["weight"]
            listaNodoPesotot.append((n, valore))
        return listaNodoPesotot

    def getGraph(self):
        return self._graph

    def detailGraph(self):
        return len(self._graph.nodes()), len(self._graph.edges())


