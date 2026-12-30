
'''
Function:
    Python Simple Clock
Author:
    Charles
'''

import turtle
import datetime


'''Move by a certain distance'''
def move(distance):
    turtle.penup()
    turtle.forward(distance)
    turtle.pendown()


'''Create clock hands'''
def createHand(name, length):
    turtle.reset()
    move(-length * 0.01)
    turtle.begin_poly()
    turtle.forward(length * 1.01)
    turtle.end_poly()
    hand = turtle.get_poly()
    turtle.register_shape(name, hand)


'''Create clock dial'''
def createClock(radius):
    turtle.reset()
    turtle.pensize(7)
    for i in range(60):
        move(radius)
        if i % 5 == 0:
            turtle.forward(20)
            move(-radius-20)
        else:
            turtle.dot(5)
            move(-radius)
        turtle.right(6)


'''Get today's weekday'''
def getWeekday(today):
    return ['Monday', 'Tuesday', 'Wednesday', 'Thursday',
            'Friday', 'Saturday', 'Sunday'][today.weekday()]


'''Get today's date'''
def getDate(today):
    return '%s-%s-%s' % (today.year, today.month, today.day)


'''Dynamically display the clock hands'''
def startTick(second_hand, minute_hand, hour_hand, printer):
    today = datetime.datetime.today()
    second = today.second + today.microsecond * 1e-6
    minute = today.minute + second / 60
    hour = (today.hour + minute / 60) % 12

    # Set the clock hands
    second_hand.setheading(6 * second)
    minute_hand.setheading(6 * minute)
    hour_hand.setheading(12 * hour)

    turtle.tracer(False)
    printer.forward(65)
    printer.write(getWeekday(today), align='center',
                  font=("Courier", 14, "bold"))
    printer.forward(120)
    printer.write('12', align='center',
                  font=("Courier", 14, "bold"))
    printer.back(250)
    printer.write(getDate(today), align='center',
                  font=("Courier", 14, "bold"))
    printer.back(145)
    printer.write('6', align='center',
                  font=("Courier", 14, "bold"))

    printer.home()
    printer.right(92.5)
    printer.forward(200)
    printer.write('3', align='center',
                  font=("Courier", 14, "bold"))
    printer.left(2.5)
    printer.back(400)
    printer.write('9', align='center',
                  font=("Courier", 14, "bold"))
    printer.home()

    printer.clear()

    turtle.tracer(True)

    # Execute every 100 milliseconds
    turtle.ontimer(
        lambda: startTick(second_hand, minute_hand,
                          hour_hand, printer), 100
    )


'''Start the clock'''
def start():
    # Hide the drawing process
    turtle.tracer(False)
    turtle.mode('logo')

    createHand('second_hand', 150)
    createHand('minute_hand', 125)
    createHand('hour_hand', 85)

    # Create second, minute and hour hands
    second_hand = turtle.Turtle()
    second_hand.shape('second_hand')

    minute_hand = turtle.Turtle()
    minute_hand.shape('minute_hand')

    hour_hand = turtle.Turtle()
    hour_hand.shape('hour_hand')

    for hand in [second_hand, minute_hand, hour_hand]:
        hand.shapesize(1, 1, 3)
        hand.speed(0)

    # Display date and text
    printer = turtle.Turtle()
    printer.hideturtle()
    printer.penup()

    createClock(160)

    # Start displaying the clock
    turtle.tracer(True)
    startTick(second_hand, minute_hand, hour_hand, printer)

    turtle.mainloop()


if __name__ == '__main__':
    start()
