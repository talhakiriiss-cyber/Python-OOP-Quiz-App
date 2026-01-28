#  Question

class Question:
    def __init__(self,text,choices,answer):
        self.text = text
        self.choices = choices
        self.answer = answer
    def checkAnswer(self, answer):
        return self.answer == answer    
    
# Quiz

class Quiz:
    def __init__(self,Questions):

        self.Questions = Questions
        self.score = 0
        self.QuestionIndex = 0


    def getQuestion(self):
        return self.Questions[self.QuestionIndex]


    def displayQuenstion(self):
        question = self.getQuestion()
        print(f"Soru {self.QuestionIndex +1 }: {question.text}")
           
        for q in question.choices:
            print("-"+ q)
        answer = input("Cevap: ")
        self.guess(answer)


    def guess(self,answer): 
        Question = self.getQuestion()

        if Question.checkAnswer(answer):
            self.score += 1
        self.QuestionIndex +=1     

        self.loadQuestion()    


    def loadQuestion(self):
        if len(self.Questions) == self.QuestionIndex:
            self.showScore()
        else:
            self.displayProgress()
            self.displayQuenstion() 


    def showScore(self):  
        print("Score :",self.score) 


    def displayProgress(self):
        totalQuestion = len(self.Questions)
        QuestionNumber = self.QuestionIndex + 1

        if QuestionNumber > totalQuestion:
            print("Quiz Bitti.")
        else:
            print(f"Question {QuestionNumber} of {totalQuestion}")    
                            

q1 = Question ("Dünyanın En Büyük Türk Kulübü Hangisi?",["Fenerbahçe","Ankaragücü","Manchester City","Real Madrid"],"Fenerbahçe")  
q2 = Question ("Türkiye Süper Ligini En Son kazanan Kulüp Hangisi?",["Fenerbahçe","Ankaragücü","Manchester City","Real Madrid"],"Galatasaray") 
q3 = Question ("Euroleague En Son kazanan Kulüp Hangisi?",["Fenerbahçe","Olimpiakos","Paris","Real Madrid"],"Fenerbahçe")  

Questions = [q1,q2,q3]

Quiz = Quiz(Questions)

Quiz.loadQuestion()


        