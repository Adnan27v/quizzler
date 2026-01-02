from tkinter import * #type: ignore
from quiz_brain import QuizBrain

THEME_COLOR = "#375362"
WHITE = "#FFFFFF"
FONT = ("Arial",20,"italic")
GREEN = "#09A125"
RED = "#D81212"

class QuizInterface:

    def __init__(self, quiz_brain: QuizBrain):
        self.quiz = quiz_brain
        self.window = Tk()
        self.window.title("Quizzler")
        self.window.config(padx= 20,pady=20, bg=THEME_COLOR)
        
        self.score = Label(text=f"Score: {self.quiz.score}",font=("Arial",12,"bold"),bg=THEME_COLOR,fg=WHITE)
        self.score.grid(row=0,column=1)

        self.canvas = Canvas(width=300,height=250, bg=WHITE, highlightthickness=0)
        self.question_text = self.canvas.create_text(
            150,
            125,
            width=280,
            text="Question text",
            fill=THEME_COLOR,
            font=FONT)
        self.canvas.grid(row=1,column=0, columnspan=2,pady=50)

        self.tick_photo = PhotoImage(file="images/true.png")
        self.tick = Button(image=self.tick_photo, highlightthickness=0, command=self.true_pressed)
        self.tick.grid(row=2,column=0)

        self.cross_photo = PhotoImage(file="images/false.png")
        self.cross = Button(image=self.cross_photo, highlightthickness=0, command=self.false_pressed)
        self.cross.grid(row=2,column=1)

        self.get_next_question()

        self.window.mainloop()

    def get_next_question(self):
        self.canvas.config(bg=WHITE)
        q_text = self.quiz.next_question()
        self.canvas.itemconfig(self.question_text, text=q_text)
    
    def true_pressed(self):
        is_right = self.quiz.check_answer("True")
        self.give_feedback(is_right)
        self.score.config(text=f"Score: {self.quiz.score}")

    def false_pressed(self):
        is_right = self.quiz.check_answer("False")
        self.give_feedback(is_right)
        self.score.config(text=f"Score: {self.quiz.score}")

    def final_score_display(self):
        self.canvas.config(bg=WHITE)
        self.canvas.itemconfig(self.question_text, text= f"Final Score: {self.quiz.score}")

    def give_feedback(self, is_right: bool):
        
        if is_right:
            self.canvas.config(bg=GREEN)
        else:
            self.canvas.config(bg=RED)
        
        if self.quiz.still_has_questions():
            self.window.after(1000,self.get_next_question)
        else:
            self.window.after(1000, self.final_score_display)
            
            # Making buttons unclickable after Quiz ends
            self.tick.config(state="disabled") 
            self.cross.config(state="disabled")