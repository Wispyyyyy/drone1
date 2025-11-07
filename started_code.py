from easytello import tello

drone = tello.Tello()

drone.takeoff()
# drone.up(30)
# for i in range(4):
#     drone.forward(30)
#     drone.cw(90)
drone.flip('l')
drone.flip('r')
drone.flip('b')
drone.flip('f')

drone.land()

