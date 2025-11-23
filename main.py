from turtle import Turtle , Screen
import pandas as pd

screen = Screen()
screen.title("US States Game")
print(screen.screensize())
#load map
screen.register_shape("blank_states_img.gif")
t = Turtle()
t.shape("blank_states_img.gif")

#load csv
data=pd.read_csv("50_states.csv")

#turtle to write name of state
t1 = Turtle()
t1.penup()
t1.hideturtle()

#score turtle
score_turtle = Turtle()
score_turtle.penup()
score_turtle.hideturtle()
score_turtle.goto(350, 350)
score_turtle.write(f"Total Score: 0/50", font=('Arial', 12, 'normal'))


#score turtle
wrong_turtle= Turtle()
wrong_turtle.penup()
wrong_turtle.hideturtle()
wrong_turtle.goto(0,0)




answer = True
score=0
while answer:

    state_name=screen.textinput("US State","Guess a state")

    if state_name is None:
        break
    #to check if data exists

    state_data = data[data.state == state_name]


    if len(state_data)==0:
        wrong_turtle.write(f"Sorry! Game Over. Total Score {score}",font=('Arial', 18, 'bold'))
        df = pd.DataFrame({'game': ['Guess US States'], 'highest_score': [score]})
        df.to_csv("score.csv", index=False)
        break
    else:
        x = int(state_data.x.iloc[0])
        y = int(state_data.y.iloc[0])

        t1.goto(x,y)
        t1.write(state_name)
        score+=1

        score_turtle.clear()  # clear previous score
        score_turtle.write(f"Total Score: {score}/50",font=('Arial', 12, 'normal'))

    if score == 50:
        wrong_turtle.write(f"Congratulations! You guessed all {total_states} states!", font=('Arial', 18, 'bold'))
        break

screen.mainloop()
