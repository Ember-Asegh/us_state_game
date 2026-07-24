import turtle, pandas

def chan_the_turtle(x_coor, y_coor, user_answer):
    chan = turtle.Turtle()
    chan.speed("fast")
    chan.hideturtle()
    chan.penup()
    chan.goto(x_coor, y_coor)
    chan.write(arg=f"{user_answer}", align="center", font=("Arial", 12, "normal"))


def get_coor(user_answer):
    """Gets the row of the user's verified state and returns the x and y values of the state """
    selected_row = statesData[statesData.state == user_answer]
    x_coor = int(selected_row["x"].iloc[0])
    y_coor = int(selected_row["y"].iloc[0])
    #iloc stands for integer location, it tells pycharm that the variable is and int so pycharm doesn't get confused
    return x_coor, y_coor


def learn_states():
    missing_states = [state for state in statesList if state not in guessed_states]
    # for state in statesList:
    #     if state not in guessed_states:
    #         missing_states.append(state)
    data = pandas.DataFrame(missing_states)
    data.to_csv("states_to_learn.csv")


my_screen = turtle.Screen()
my_screen.title("U.S. States Game")

image = "blank_states_img.gif"
my_screen.addshape(image)
turtle.shape(image)


# def get_mouse_click_coor(x, y):
#     print(x,y)
#
# turtle.onscreenclick(get_mouse_click_coor)


statesData = pandas.read_csv("50_states.csv")
# Using lists
statesList = statesData.state.to_list()
print(statesList)





# def verify_word(user_answer):
#     tryout = user_answer.split()
#     new_tryout = []
#     for word in tryout:
#         cap_word = word.capitalize()
#         new_tryout.append(cap_word)
#
#     formatted_word = " ".join(new_tryout)
#     return formatted_word



answer = my_screen.textinput("Guess the State", "Enter a states name: ").title()

guessed_states = []
# guessing = True
while len(guessed_states) < 50:
    if answer is None or answer == "Exit":
        learn_states()
        break

    # verified_answer = answer.title()

    if (answer in statesList) and (answer not in guessed_states):
        guessed_states.append(answer)
        x, y = get_coor(answer)
        chan_the_turtle(x, y, answer)


        # if len(guessed_states) == 50:
        #     guessing = False
        #     break
    answer = my_screen.textinput(f"{len(guessed_states)}/50 States Guessed",
                                 "What's another states name: ").title()

# my_screen.exitonclick()


