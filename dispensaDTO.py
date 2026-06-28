from dataclasses import dataclass


@dataclass
class Oggetto:
    OggettoId
    Name
    Country

    #TIPO DI VARIABILI DA ASSOCCIARE AGLI ATTRIBUTI
    : int
    :str
    :float
    :None

    #ESEMPI DI VARIABILI DA SALVARE IN MODO PARTICOLARE
    data: datetime.date
    dictResult: dict = field(default_factory=dict)


    def __eq__(self, other):
        return self.OggettoId == other.OggettoId
    def __hash__(self):
        return hash(self.OggettoId)
    def __str__(self):
        return f"{self.Name} - ({self.OggettoId})"