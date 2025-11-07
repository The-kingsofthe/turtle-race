from turtle import Turtle, Screen
import random

# Set up screen
window = Screen()
window.setup(width=1000, height=1000)
window.title("Turtle race game")

# Create turtles
sam = Turtle()
tom = Turtle()
john = Turtle()

# Set turtle attributes
sam.shape("turtle")
tom.shape("turtle")
john.shape("turtle")

sam.color("red")
tom.color("blue")
john.color("green")

# Position turtles at the starting line
def moving():
    sam.penup()
    tom.penup()
    john.penup()

    sam.goto(-480, 100)  # Top position
    tom.goto(-480, 0)    # Middle position
    john.goto(-480, -100) # Bottom position

moving()

# Ask user for their bet
user_bet = window.textinput("Place your bet!", "Which turtle will win the race? (red/blue/green): ")

# Function to display the race result
def display_result(is_winner):
    result = Turtle()
    result.hideturtle()
    result.penup()
    result.goto(0, 0)
    result.pendown()
    if is_winner:
        window.bgcolor("dark green")
        result.color("white")
        result.write("You Win!", align="center", font=("Arial", 28, "normal"))
    else:
        window.bgcolor("medium violet red")
        result.color("white")
        result.write("You Lose!", align="center", font=("Arial", 28, "normal"))

# Function to race turtles
def start_race():
    is_race_on = True
    winner = None  # Track the winning turtle
    while is_race_on:
        # Move turtles randomly
        sam.forward(random.randint(1, 10))
        tom.forward(random.randint(1, 10))
        john.forward(random.randint(1, 10))

        # Check if any turtle has crossed the finish line
        if sam.xcor() > 480:
            winner = "red"
            is_race_on = False
        elif tom.xcor() > 480:
            winner = "blue"
            is_race_on = False
        elif john.xcor() > 480:
            winner = "green"
            is_race_on = False
    
    # Check if the user won the bet
    is_winner = (user_bet == winner)
    display_result(is_winner)

# Start the race
start_race()

# Close window on click
window.exitonclick()




    

