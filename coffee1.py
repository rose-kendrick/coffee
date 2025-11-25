import numpy as np 
from matplotlib import pyplot as pp 
import random 

class coffee():
    '''A new class that tracks the distribution of 
    cream in a coffee cup.
    
    Usage: cup = coffee(nparticles)
    '''
    def __init__(self,nparticles):
        self.nParticles = nparticles
        self.x = np.zeros(nparticles)
        self.y = np.zeros(nparticles)

    def updatePosition(self):
        '''Advance the position of the milk particles
        by 1 step.'''
        for i in range(self.nParticles):
            self.x[i] = self.x[i] + random.uniform(-1,1) 
            self.y[i] = self.y[i] + random.uniform(-1,1) 

            if self.x[i] > 100:
                self.x[i] = 100
            if self.x[i] < -100:
                self.x[i] = -100
            if self.y[i] > 100:
                self.y[i] = 100
            if self.y[i] < -100:
                self.y[i] = -100
        return 0

    def plotDist(self,sp):
        pp.subplot(sp)
        pp.scatter(self.x,self.y)
        pp.xlim([-100,100])
        pp.ylim([-100,100])

nParticles = 500
newCup = coffee(nParticles)

t = 0
tmax = 1.e4
subplot = 221

while t <= tmax:
    if t == 0 or t == 100 or t == 1000 or t == tmax:
        newCup.plotDist(subplot)
        subplot += 1
    
    newCup.updatePosition()

    t += 1



pp.savefig('plot.png')