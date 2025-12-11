import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)
player = Player()
car_manager = CarManager()
scoreboard = Scoreboard()

screen.listen()
screen.onkey(player.go_up, "Up")


game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()
    car_manager.create_car()
    car_manager.move_car()

    # detect collision of Player with cars
    for cars in car_manager.all_cars:
        if cars.distance(player) < 20:
           game_is_on = False
           scoreboard.game_over()


    # meet finish line
    if player.is_at_finish_lines():
        player.restart()
        car_manager.speed_increment()
        scoreboard.increase_level()

screen.exitonclick()
