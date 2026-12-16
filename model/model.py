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
        self.magazzini={}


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

        if tratta is None:  # database non raggiungibile
            return

        if len(self.magazzini) == 0:
            lista_magazzini = DAO.get_magazzino()
            if lista_magazzini is not None:
                for m in lista_magazzini:
                    self.magazzini[m.id] = m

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

            if d['weight'] < soglia:
                peso_min+=1
            elif  d['weight'] > soglia:
                    peso_max+=1


        return peso_min,peso_max




    """Implementare la parte di ricerca del cammino minimo"""
    # TODO

    def cammino_minimo(self,soglia):

      grafo_filtrato=nx.Graph()

      for u,v,d in self.G.edges(data=True):

          if d['weight']> soglia:

              grafo_filtrato.add_edge(u,v,weight=d['weight'])

      cammino_migliore=[]
      miglior_costo=None

      for partenza in grafo_filtrato:

          cammini=nx.shortest_path(grafo_filtrato,source=partenza,weight='weight')

          for arrivo, cammino in cammini.items():
              if len(cammino) >= 3:  # almeno 3 nodi = almeno 2 archi
                  costo = nx.path_weight(grafo_filtrato, cammino, weight='weight')
                  if miglior_costo is None or costo < miglior_costo:
                      miglior_costo = costo
                      cammino_migliore = cammino

      return cammino_migliore



    def cammino_minimo_ricorsivo(self,soglia):

        self._grafo_filtrato=nx.Graph()

        for u,v,d in self.G.edges(data=True):
            if d['weight'] > soglia:
                self._grafo_filtrato.add_edge(u,v,weight=d['weight'])

        self._cammino_migliore=[]
        self._costo_migliore=None

        for partenza in self._grafo_filtrato.nodes:
            self._ricorsione([partenza],0)

        return self._cammino_migliore





    def _ricorsione(self, parziale, costo_parziale):

                # A) potatura: se il costo ha già raggiunto il migliore, inutile continuare
                if self._costo_migliore is not None and costo_parziale >= self._costo_migliore:
                    return

                # B) almeno 3 nodi (= almeno 2 archi): soluzione valida e migliore della precedente
                if len(parziale) >= 3:
                    self._costo_migliore = costo_parziale
                    self._cammino_migliore = list(parziale)  # copia della lista

                # C) provo ad allungare il cammino con ogni vicino non ancora visitato
                ultimo = parziale[-1]
                for vicino in self._grafo_filtrato.neighbors(ultimo):
                    if vicino not in parziale:
                        peso = self._grafo_filtrato[ultimo][vicino]['weight']
                        parziale.append(vicino)  # faccio il passo
                        self._ricorsione(parziale, costo_parziale + peso)  # continuo da lì
                        parziale.pop()  # torno indietro

    def get_archi_cammino(self, cammino):
                """
				Trasforma la lista di nodi del cammino nella lista dei suoi archi
				:return: lista di tuple (magazzino_partenza, magazzino_arrivo, peso)
				"""
                archi = []
                for i in range(len(cammino) - 1):
                    u = cammino[i]
                    v = cammino[i + 1]
                    archi.append((self.magazzini.get(u), self.magazzini.get(v), self.G[u][v]['weight']))
                return archi

























