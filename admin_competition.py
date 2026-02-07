import json
from datetime import datetime
def competition_create_db(request,mysql):
    competition_name=request.form.get("competition_name")
    competition_topic=request.form.get("competition_topic")
    competition_duration=request.form.get("duration")
    registration_starting=datetime.strptime(request.form.get("registration_time_start"),"%Y-%m-%dT%H:%M")
    registration_ending=datetime.strptime(request.form.get("registration_time_end"),"%Y-%m-%dT%H:%M")
    competition_starting=datetime.strptime(request.form.get("competition_time_start"),"%Y-%m-%dT%H:%M")
    competition_ending=datetime.strptime(request.form.get("competition_time_end"),"%Y-%m-%dT%H:%M")
    number_of_questions=request.form.get("number_of_questions")
    question=request.files["question"]

    if question.filename.endswith(".json"):#check it is a json file 
        data=json.load(question)
    else:
        return False
    cur=mysql.connection.cursor()

    cur.execute("select name from competition where name=%s",(competition_name,))
    records=cur.fetchall()
    if len(records)>0:
        cur.close()
        return False
    else:
        cur.execute("insert into competition(name,topic,registration_starting,registration_ending,competition_starting,competition_ending,competition_duration,number_of_questions,question) values(%s,%s,%s,%s,%s,%s,%s,%s,%s)",(competition_name,competition_topic,registration_starting,registration_ending,competition_starting,competition_ending,competition_duration,number_of_questions,json.dumps(data)))
        mysql.connection.commit()
        cur.close()
        return True

def competition_list(mysql):
    cur=mysql.connection.cursor()
    cur.execute("select * from competition")
    results=cur.fetchall()
    cur.close()
    competitions=[]
    for i in results:
        competitions.append({"name":i[0],"topic":i[1],"registration_start":i[2],"registration_end":i[3],"competition_start":i[4],"competition_end":i[5],"competition_duration":i[6]})
    return competitions

def competition_details(mysql,email):
    cur=mysql.connection.cursor()
    cur.execute("select * from competition order by registration_starting desc")
    results=cur.fetchall()
    # cur.close()
    competitions=[]
    for i in results:
        cur.execute("select * from competition_participaters where competition_name=%s and email=%s",(i[0],email))
        result=cur.fetchall()
        registered=True if(len(result)==1) else False
        cur.execute("select * from competition_result where competition_name=%s and email=%s",(i[0],email))
        result=cur.fetchall()
        completed=True if(len(result)==1) else False
        competitions.append({"name":i[0],"topic":i[1],"registration_start":i[2],"registration_end":i[3],"competition_start":i[4],"competition_end":i[5],"competition_duration":i[6],"number_of_questions":i[7],"questions":i[8],"registered":registered,"completed":completed})
    cur.close()
    return competitions

def competitions(mysql):
    cur=mysql.connection.cursor()
    cur.execute("select name from competition")
    competitions=[]
    result=cur.fetchall()
    cur.close()
    for i in result:
        competitions.append(i[0])
    return competitions

def competition_participaters(mysql,name):
    cur=mysql.connection.cursor()
    cur.execute("select email from competition_participaters where competition_name=%s",(name,))
    result=cur.fetchall()
    emails=[]
    for i in result:
        emails.append(i[0])
    participaters=[]
    for email in emails:
        cur.execute("select first_name,last_name,mobile_no from user_details where email=%s",(email,))
        result=cur.fetchall()
        for i in result:
            now=datetime.now()
            participaters.append({"name":i[0]+" "+i[1],"mobile":i[2],"email":email})
    cur.close()
    return participaters

def questions(mysql,name):
    cur=mysql.connection.cursor()
    cur.execute("select question from competition where name=%s",(name,))
    result=cur.fetchone()
    cur.close()
    question=json.loads(result[0])
    question_number=range(1,len(question)+1)
    index=0
    for i in question:
        i["q_no"]=question_number[index]
        index=index+1
    return question

def competition_duration(mysql,competition_name):
    cur=mysql.connection.cursor()
    cur.execute("select competition_duration from competition where name=%s",(competition_name,))
    result=cur.fetchone()
    cur.close()
    return result[0]

def store_competition_result(email,competition_name,correct_answers,wrong_answers,percentage,total_questions,mysql):
    cur=mysql.connection.cursor()
    cur.execute("select * from competition_result where email=%s and competition_name=%s",(email,competition_name))
    result=cur.fetchall()
    if(len(result)<1):
        cur.execute("select first_name,last_name,mobile_no from user_details where email=%s",(email,))
        result=cur.fetchone()
        name=result[0]+" "+result[1]
        mobile=result[2]
        cur.execute("insert into competition_result(competition_name,name,email,mobile,total_questions,correct_answers,wrong_answers,percentage) values(%s,%s,%s,%s,%s,%s,%s,%s)",(competition_name,name,email,mobile,total_questions,correct_answers,wrong_answers,percentage))
        mysql.connection.commit()
    cur.close()

def competition_scores(mysql,competition_name):
    cur=mysql.connection.cursor()
    cur.execute("select name,email,mobile,total_questions,correct_answers,wrong_answers,percentage from competition_result where competition_name=%s",(competition_name,))
    result=cur.fetchall()
    cur.close()
    scores=[]
    for i in result:
        scores.append({"name":i[0],"email":i[1],"mobile":i[2],"total_questions":i[3],"correct_answers":i[4],"wrong_answers":i[5],"percentage":i[6]})
    return scores

def get_competiton_result(mysql,email):
    cur=mysql.connection.cursor()
    cur.execute("select competition_name,total_questions,correct_answers,wrong_answers,percentage from competition_result where email=%s",(email,))
    result=cur.fetchall()
    cur.close()
    scores=[]
    for i in result:
        scores.append({"competition_name":i[0],"total_questions":i[1],"correct_answers":i[2],"wrong_answers":i[3],"percentage":i[4]})
    return scores

def leader_board(mysql):    
    cur=mysql.connection.cursor()
    cur.execute("select distinct email from competition_result")
    emails=cur.fetchall() 
    emails=[email[0] for email in emails]
    result=[]
    for email in emails:
        cur.execute("select name,sum(percentage) as score from competition_result where email=%s",(email,))
        data=cur.fetchone()
        result.append({"name":data[0],"email":email,"score":data[1]})
    cur.close()
    sorted_result=sorted(result,key=lambda x: x["score"],reverse=True)
    return sorted_result