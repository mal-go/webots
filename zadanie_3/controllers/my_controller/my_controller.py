from controller import Robot, DistanceSensor, Motor
import random
MAX_SPEED = 6.28
leftSpeed  = 0.25 * MAX_SPEED
rightSpeed = 0.25 * MAX_SPEED

# create the Robot instance.
robot = Robot()

# get the time step of the current world (time in [ms] of a simulation step)
timestep = int(robot.getBasicTimeStep())

# initialize devices
ps = []
psNames = [
    'ps0', 'ps1', 'ps2', 'ps3',
    'ps4', 'ps5', 'ps6', 'ps7'
]

for i in range(8):
    ps.append(robot.getDevice(psNames[i]))
    ps[i].enable(timestep)

leftMotor = robot.getDevice('left wheel motor')
rightMotor = robot.getDevice('right wheel motor')
kamera=robot.getDevice('camera')
kamera.enable(timestep)
leftMotor.setPosition(float('inf'))
rightMotor.setPosition(float('inf'))
leftMotor.setVelocity(0.0)
rightMotor.setVelocity(0.0)

czy_szukanie=1
szukanie=177
jakosc=[0,0,0,0]
krok=0
kierunek=[0,133,89,44]
obrot=177
kolor=0
def kolor_pola(x,y):
    cameraData = kamera.getImage()
    return kamera.imageGetGray(cameraData, kamera.getWidth(), x, y)
    
while robot.step(timestep) != -1:
    leftMotor.setVelocity(0)
    rightMotor.setVelocity(0)
    
    if czy_szukanie==1:
        if szukanie>0:        
            leftMotor.setVelocity(-leftSpeed)
            rightMotor.setVelocity(rightSpeed)
            szukanie-=1
            if 176-szukanie in kierunek:
                jakosc[kierunek.index(176-szukanie)]=kolor_pola(kamera.getWidth()//2,kamera.getHeight()-1)

        else:czy_szukanie=2
     
    elif czy_szukanie==2:
        brak_sciany=[ps[0].getValue()<100,ps[2].getValue()<100,ps[4].getValue()<100,ps[5].getValue()<100]
        #print(brak_sciany)
        for i in range(4):
            jakosc[i]=jakosc[i]*brak_sciany[i]
        #print(jakosc)
        r=random.random()
        if r<jakosc[0]/sum(jakosc): k=0
        elif r<(jakosc[0]+jakosc[1])/sum(jakosc): k=1
        elif r<(jakosc[0]+jakosc[1]+jakosc[2])/sum(jakosc): k=2
        else: k=3
        kolor=jakosc[k]
        if max(jakosc)>228:
            print("znaleziono cel!")
            break
        #print(k)
        obrot=kierunek[k]
        krok=125
        czy_szukanie=0
        
    elif czy_szukanie==0:       
        if obrot>0:
            leftMotor.setVelocity(-leftSpeed)
            rightMotor.setVelocity(rightSpeed)
            obrot-=1
        elif krok>0:
            leftMotor.setVelocity(leftSpeed)
            rightMotor.setVelocity(rightSpeed)
            krok-=1
        else:
            czy_szukanie=1 
            szukanie=177

            
              
            

    
            