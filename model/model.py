import copy

from database.DAO import DAO


class Model:
    def __init__(self):
        self._Eventimigliori = []
        self._listNerc = None
        self._listEvents = None
        self.loadNerc()


    def worstCase(self, nerc, maxY, maxH):
        self._Eventimigliori = []
        self._maxCustumers = 0

        # recuperiamo tutti gli eventi aventi come nerc quello passato dall'utente
        self.loadEvents(nerc)
        self.ricorsione([], maxY, maxH,0)
        return (self._Eventimigliori, self._maxCustumers)


# voglio creare dei SOTTOINSIEMI degli eventi traovati, quindi andrò a scorrere la lista tenendo in considerazione
# la posizione dell'ultimo elemento inseritos

    def ricorsione(self, parziale, maxY, maxH, pos):
        costumers = self.calcolaCustumers(parziale)
        if costumers > self._maxCustumers:
            self._maxCustumers = costumers
            self._Eventimigliori = copy.deepcopy(parziale)
            print(parziale,costumers)

        for i in range(pos, len(self._listEvents)):
            evento = self._listEvents[i]

            # controlo sugli anni, l'ho faccio qui in modo da poter interrompre il ciclo in questione
            # se viene sforato il vincolo degli anni sicuramente anche tutti gli eventi che seguono nella lista lo sforeranno
            if len(parziale) > 0:
                # controllo sugli anni: la lista di eventi l'ho ordinata quindi
                # devo verificare solo che l'anno de primo evento inserito in parziale + numMaxAnni < anno dell'evento passato
                anno_iniziale = parziale[0].date_event_began.year
                if evento.date_event_began.year > (anno_iniziale + maxY):
                    break

            if self.aggiuntaPossibile (parziale,evento, maxH):
                parziale.append(evento)
                self.ricorsione(parziale, maxY, maxH, i+1)
                parziale.pop()


    def aggiuntaPossibile(self,parziale, evento, maxH ):
        # controllo sulle ore:
        oreDisutilizzo = self.calcolaOre(parziale)
        oreDaAggiungere = (evento.date_event_finished - evento.date_event_began).total_seconds()/3600
        if (oreDisutilizzo + oreDaAggiungere) > maxH:
            return False

        return True

    def calcolaOre(self, parziale):
        tot = 0
        for e in parziale:
            diff = e.date_event_finished - e.date_event_began
            tot = tot + (diff.total_seconds()/3600)
        return tot

    def calcolaCustumers(self, parziale):
        n = 0
        for e in parziale:
            n = n + e.customers_affected
        return n

    def loadEvents(self, nerc):
        self._listEvents = DAO.getAllEvents(nerc)

    def loadNerc(self):
        self._listNerc = DAO.getAllNerc()


    @property
    def listNerc(self):
        return self._listNerc