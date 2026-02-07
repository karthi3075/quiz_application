import random
import json
def question(mysql,main_topic,sub_topic):
    cur=mysql.connection.cursor()
    #select the questions based on the tile 
    cur.execute("select questions from quiz_questions where main_topic=%s and sub_topic=%s",(main_topic,sub_topic))
    data=cur.fetchone()
    ques=json.loads(data[0]) #convert the database stored string format to json format it will be dictionary
    if len(ques)<10:#database contains below 10 questions it only takes that count of questions
        quiz_questions=random.sample(ques,len(ques))
    else:
        quiz_questions=random.sample(ques,10) #random select 10 questions from the dictionary
    #assing question number for the questions for questions validation
    question_number=range(1,len(quiz_questions)+1)
    index=0
    for i in quiz_questions:
        i["q_no"]=question_number[index]
        index=index+1
    return quiz_questions #return questions with q_no 