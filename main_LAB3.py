from UE import UE
from UAV import UAV
from plotInit import plotInit
from hammingDistance import hammingDistance
import matplotlib.pyplot as plt
import numpy as np
from DeepQ_learning import DQN
from isflyZone import isflyZone
import time

State = ['x', 'y']
Action = ['down', 'right', 'up', 'down', 'left-down', 'right-up', 'left-up', 'right-down']
userPosition = [75, 25]

DeepQ_model = DQN(len(State), len(Action))
ue = UE(userPosition)
uav = UAV()
f, graph = plotInit(ue.position, uav.position) #plot
allSuccess = 0   # avoid overfitting
islearning = True
EPISODE = 1

MAXEPOCH = 1000
MAXEPISODE = 3000
epsilon = 0.5  # 50% probability of randomly choosing actions
epsilonMax = 0.95
epsilonStep = (epsilonMax - epsilon)/MAXEPISODE # epsilon will increase with episode


while True:
    step = 0
    success = False
    uav.uavReset()
    oldPosition = list(np.copy(uav.position))  # reset UAV position

    for i in range (MAXEPOCH):
        action = DeepQ_model.choose_action(list(np.copy(oldPosition)), epsilon)
        
        newPosition = list(np.copy(uav.fly(action)))

        if EPISODE <= 3 : # plot the results of the first three episodes      
            graph.set_xdata(newPosition[0])
            graph.set_ydata(newPosition[1])
            f.canvas.draw()
            f.canvas.flush_events()
            time.sleep(0.01)
        if EPISODE > (MAXEPISODE-3):  # plot the results of the last three episodes      
            graph.set_xdata(newPosition[0])
            graph.set_ydata(newPosition[1])
            f.canvas.draw()
            f.canvas.flush_events()
            time.sleep(0.1)

        distance = hammingDistance(ue.position, uav.position)

######### reward #########

        # if distance < 10:
            #  [TO DO]
            # success == True
            # terminal == True
            
        # if isflyZone(newPosition):
           #  [TO DO]
           # terminal == True

#########        #########

        if islearning == True:
            DeepQ_model.store_transition(list(np.copy(oldPosition)), action, reward, list(np.copy(newPosition)))
            if step > 100 and step % 5 == 0:
                DeepQ_model.learn()
        
        if terminal == True:
            print("episode=", EPISODE, end=",")
            print("Flying step=", step)
            break
        
        oldPosition = list(np.copy(newPosition))
        step += 1

    if success == True:  #Early stopping
        allSuccess += 1
        if allSuccess == 10 and EPISODE >= 200: # If UAV success for ten consecutive episodes.
            print('Early stop')
            islearning = False
            EPISODE = MAXEPISODE-3
            epsilon = epsilonMax
            epsilonStep = 0
    else:
        allSuccess = 0
    
    epsilon += epsilonStep
    EPISODE += 1
    if EPISODE > MAXEPISODE:
        break

plt.ioff()
plt.show()



