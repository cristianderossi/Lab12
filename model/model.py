import networkx as nx

from database.dao import DAO


FATTORE_STRADA = {
    'autostrada':1,
    'statale':1.5,
    'sterrata':2}


class Model:
    def __init__(self):
        """Definire le strutture dati utili"""
        # TODO

        self.G=nx.Graph()

    def build_weighted_graph(self, year: int):
        """
        Costruisce il grafo pesato dei magazzini considerando solo le rotte con campo `anno` <= year passato
        come argomento.
        Il peso del grafo è dato dal prodotto "distanza * fattore_strada"
        """
        # TODO

        if self.G is None:
            self.G=nx.Graph()

        self.G.clear()

        tratta=DAO.get_tratta(anno_utente=year)

        for r in tratta:
            peso=r.distanza*FATTORE_STRADA[r.tipo_strada]

            self.G.add_edge(r.id_magazzino1,r.id_magazzino2,weight=peso)




    def get_edges_weight_min_max(self):
        """
        Restituisce min e max peso degli archi nel grafo
        :return: il peso minimo degli archi nel grafo
        :return: il peso massimo degli archi nel grafo
        """
        # TODO

        pesi=[]

        for u,v,d in self.G.edges(data=True):
            pesi.append(d['weight'])

        if len(pesi)==0:

            return None,None

        return min(pesi),max(pesi)




    def count_edges_by_threshold(self, soglia):
        """
        Conta il numero di archi con peso < soglia e > soglia
        :param soglia: soglia da considerare nel conteggio degli archi
        :return minori: archi con peso < soglia
        :return maggiori: archi con peso > soglia
        """
        # TODO


        peso_min=0
        peso_max=0

        for u,v,d in self.G.edges(data=True):

            if d['weight'] < peso_min:
                peso_min+=1
            elif  d['weight'] > peso_max:
                    peso_max+=1

        if len(peso_min)==0:

            return None,None

        if len(peso_max)==0:
            return None,None

        return peso_min,peso_max





    """Implementare la parte di ricerca del cammino minimo"""
    # TODO
