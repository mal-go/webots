from controller import Robot
from controller import Motor

robot = Robot()
timestep = int(robot.getBasicTimeStep())
ds = []
dsNames = ['ds_1', 'ds_2','ds_3']
for i in range(3):
    ds.append(robot.getDevice(dsNames[i]))
    ds[i].enable(timestep)
wheels = []
wheelsNames = ['wheel1', 'wheel2', 'wheel3', 'wheel4']
for i in range(4):
    wheels.append(robot.getDevice(wheelsNames[i]))
    wheels[i].setPosition(float('inf'))
    wheels[i].setVelocity(0.0)
    
    
wait=0 # do obrotu po wykryciu krawędzi
szuka=1
wypchnal=0
while robot.step(timestep) != -1:
    if wypchnal==1 and wait==0:
        szuka=1
        wypchnal=0
    if szuka==1:
        leftSpeed=1
        rightSpeed=-1

        if ds[0].getValue()<1:
            szuka=0
    else:
            
        if wait==0:
            leftSpeed = 1.0
            rightSpeed = 1.0    
        
        if ((ds[1].getValue() > 500) or ((ds[2].getValue() > 500))) and wait==0:
            wypchnal=1
            leftSpeed=1
            rightSpeed=-1
            wait=500
            
        wait=max(0,wait-1)
    
    wheels[0].setVelocity(leftSpeed)
    wheels[1].setVelocity(leftSpeed)
    wheels[2].setVelocity(rightSpeed)
    wheels[3].setVelocity(rightSpeed)
    #print(szuka,wait,ds[0].getValue(),ds[1].getValue(),ds[2].getValue())
