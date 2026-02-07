def score(form_input,questions):
    #this functions takes user input and questions with answer as a dictionary and validate then return a score
    count=0
    for question in questions:
        if question["q_no"] in form_input and question["answer"]==form_input[question["q_no"]]:
            count+=1
    return count
    
#the get_msg function for return a string message to the user
def get_msg(score,total_questions):
    if(score==total_questions):
        return "Excellent"
    elif(score>total_questions/2):
        return "Good"
    else:
       return "Practice"
