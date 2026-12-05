from database.DAO import DAO


class Model:
    def __init__(self):
        self._solBest = []
        self._listNerc = None
        self._listEvents = None
        self.loadNerc()


    def worstCase(self, nerc, maxY, maxH):

        # recuperiamo tutti gli eventi aventi come nerc quello passato dall'utente
        self.loadEvents(nerc)
        self.ricorsione([], maxY, maxH)

    def ricorsione(self, parziale, maxY, maxH):
        if self.calcolaOre(parziale) > maxH:
            finale = parziale[: -1]
            print(finale)
            return
        else:
            for evento in self._listEvents:
                if self.aggiuntaPossibile ( parziale,evento, maxY):
                    parziale.append(evento)
                    self.ricorsione(parziale, maxY, maxH)
                    parziale.pop()


    def aggiuntaPossibile(self,parziale, evento, maxY ):

        if len(parziale) == 0:
            return True

        for e in parziale:
            if e.id == evento.id:
                return False

        anno_minore = 2015
        for e in parziale:
            if e.date_event_began.year < anno_minore:
                anno_minore = e.date_event_began.year

        if abs(evento.date_event_began.year - anno_minore) > maxY:
            return False

        return True

    def calcolaOre(self, parziale):
        tot = 0
        for e in parziale:
            diff = e.date_event_began - e.date_event_finished
            tot = tot + (diff.total_seconds()/3600)
        return tot



    def loadEvents(self, nerc):
        self._listEvents = DAO.getAllEvents(nerc)

    def loadNerc(self):
        self._listNerc = DAO.getAllNerc()


    @property
    def listNerc(self):
        return self._listNerc