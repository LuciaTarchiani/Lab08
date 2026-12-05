from model.model import Model
from model.nerc import Nerc

mdl = Model()
n = Nerc(8,"RFC")
mdl.loadEvents(n)
#for e in mdl._listEvents:
    #print(e)

mdl.worstCase(n,3, 100)

