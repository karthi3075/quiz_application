from flask import Flask,render_template,request,session,redirect,url_for
import quizz_questions
import user_details
import get_form_input
import validate
from datetime import datetime, timedelta, timezone
import random
import send_email

# IST is UTC +5:30
ist_offset = timezone(timedelta(hours=5, minutes=30))
from flask_mysqldb import MySQL   #for connect mysql database
import admin
import admin_competition
import json  #for handle json data
from dotenv import load_dotenv   #for using environmental variables
import os
try:
    # Python 3.9+ (local machine or upgraded server)
    from zoneinfo import ZoneInfo
except ImportError:
    # Python 3.8 (PythonAnywhere free tier)
    from backports.zoneinfo import ZoneInfo
app=Flask(__name__)
load_dotenv()   #load the environmental variables
#set secret_key for using session
#app.secret_key=os.getenv("secrete_key")  #get the secrete_key environmental variable from .env file
app.secret_key="test"
#below statements are used to connect mysql database

app.config['MYSQL_HOST']="localhost"
app.config['MYSQL_USER']="root"
app.config['MYSQL_PASSWORD']=""
app.config['MYSQL_DB']="quiz"
mysql=MySQL(app)
    
# app.config['MYSQL_HOST']=os.getenv("host")
# app.config['MYSQL_USER']=os.getenv("user")
# app.config['MYSQL_PASSWORD']=os.getenv("password")
# app.config['MYSQL_DB']=os.getenv("database")

# mysql=MySQL(app)

#the route / is used to display index page of the website
@app.route('/')
def login():
    return render_template("login.html") #login.html is a index page of the web application

#the /home route is the first interface for the user
@app.route('/home')
def home():
    return render_template("home.html")

#the /create_user route show a user registeration form
@app.route('/create_user')
def create_user():
    #after some refresh in create_user.html page the data want to display the page so initialize the inputs
    inputs={
        "first_name":"",
        "last_name":"",
        "email1":"",
        "mobile_no":"",
        "password1":"",
        "password2":"",
        "otp":""
    }
    return render_template("create_user.html",inputs=inputs) #pass the default inputs to the create_user.html page 

@app.route("/check_otp",methods=["POST","GET"])
def check_otp():
    receiver_email=request.form.get("email1")
    otp=random.randint(111111,999999)
    send_email.send_otp(receiver_email,"User Registration",otp)
    session["otp"]=otp
    session["register_details"]=request.form
    return render_template("create_user_otp_validate.html")

#after user enter user details the data is submitted in the route /validate_user_details for validate the data 
@app.route("/validate_user_details",methods=["POST","GET"])
def validate_user_details():
    data=session["register_details"]
    session.pop("register_details")
    otp=request.form.get("otp")
    if otp==str(session["otp"]):     
        user=user_details.validate_inputs(data)#call the validate_inputs functions from user_details module and pass form inputs
        if "password" not in user: #check if the password key is available in validate_inputs returned user dictionary
            #if password key not available then show a login page with error msg so pass msg to create_user.html page
            return render_template("create_user.html",inputs=user,msg="password and re-password must be same")
        #if password key is availabel then store the data into mysql database
        register=user_details.register_user(user,mysql) #call the register_user function with user data and mysql connection variable
        #shows some register details in register_msg.html page so pass register variable to the page
        return render_template("register_msg.html",data=register)
    else:
        return render_template("create_user_otp_validate.html",msg="invalid otp")

#after user enter email and password in user login the data is submitted in the route
@app.route('/validate1',methods=["POST","GET"])
def validate1():
    #get username and password from login form
    #username is email id of the user
    username=request.form.get("username")
    password=request.form.get("password")
    role="user" #assign the role user for pass the variable to user_details function for validate it is a valid user
    if(user_details.user_details(username,password,mysql,role)):
        session.clear() #clear all the data from session
        session["email"]=username #store email id in session for handle quiz score page
        username=user_details.find_username(username,mysql,role) #find the name of the user based on email
        session["username"]=username #store username in session
        return redirect(url_for("home")) #valid user redirect to the user interface
    else:
        return render_template("login.html",msg="invalid username or password")   #user is not available then show a login page with error msg    

#after user enter email and password in admin login the data is submitted in the route
@app.route('/check_admin',methods=["POST","GET"])
def check_admin():
    username=request.form.get("username")
    password=request.form.get("password")
    email=username
    role="admin" #store role admin for check the admin data is available in database
    if(user_details.user_details(username,password,mysql,role)):#check the admin is available in database
        username=user_details.find_username(username,mysql,role) #find the admin name
        session.clear()
        session["admin"]=username
        session["email"]=email
        # send_email.send_otp(email,"login suceessfully",123)
        return redirect(url_for("admin_page")) #valid admin redirect to the admin page
    else:
        return render_template("login.html",msg="invalid username or password")       #admin is not available then show a login page with error msg    

#the /topics route show a list of quiz topics for the user
@app.route("/topics")
def topics():
    main_topics=admin.get_main_topics(mysql) #call the find_topics function for get quiz topics from database
    return render_template("topics.html",main_topics=main_topics,length=len(main_topics))

@app.route("/topics/<main_topic>")
def quiz_sub_topics(main_topic):
    sub_topics=admin.get_sub_topics(mysql,main_topic)
    return render_template("sub_topics_questions.html",sub_topics=sub_topics,main_topic=main_topic,length=len(sub_topics))

#the below route show the quiz questions for the user
#it take the title from the url and display questions based on url tilte
@app.route("/questions/<main_topic>/<sub_topic>")
def set_questions(main_topic,sub_topic):
    questions=quizz_questions.question(mysql,main_topic,sub_topic) #get 10 questions for quiz from the question function
    session["questions"]=questions  #store questions in session
    return render_template("questions.html",questions=questions,main_topic=main_topic,sub_topic=sub_topic,length=len(questions)) #displays questions page with tilte for create dynamic url in questions page on submit

#after the user submit the answers for the quiz questions then the answers are submitted to the route
@app.route("/check/<main_topic>/<sub_topic>",methods=["POST","GET"])
def check(main_topic,sub_topic):
    form_input=get_form_input.input_answer(request.form)#convert user entered data into specific format
    score=validate.score(form_input,session["questions"]) #pass the user entered answer data and questions with answer for validate the answers
    msg=validate.get_msg(score,len(session["questions"])) # get the message based on the score
    #after calculate the score it must be stored in database
    #i want to store date and time into database to find the data and time and store it
    now=datetime.now(ist_offset)
    date1=now.strftime("%d/%m/%Y")
    time1=now.strftime("%I:%M:%S %p")
    status=user_details.store_score_db(session.get("email"),main_topic,sub_topic,date1,time1,score,len(session["questions"]),mysql)#store the data based on email
    return render_template("result.html",score=score,msg=msg,questions=session["questions"],form_input=form_input,total_questions=len(session["questions"]))
    # if status:
    #     return render_template("result.html",score=score,msg=msg,questions=session["questions"],form_input=form_input,total_questions=len(session["questions"]))#result.html page is used to rectifice the answers
    # else:
    #     return render_template("result.html",score=score,msg=msg,questions=session["questions"],form_input=form_input,total_questions=len(session["questions"]),failed="your response already saved")#result.html page is used to rectifice the answers

#the /score route is used to display a specific user quiz result 
@app.route('/score')
def score():
    scores=user_details.get_scores(session.get("email"),mysql)
    return render_template("score.html",data=scores,length=len(scores))

#the /admin_page route shows the admin interface 
@app.route("/admin_page")
def admin_page():
    return render_template("admin_page.html")

#this route is used to view the users list and delete the user
@app.route("/view_users")
def view_users():
    users=admin.get_users(mysql)#get the users list from database
    return render_template("view_users.html",data=users,length=len(users))#for display user list

#the /add_questions route  shows the question adding page in admin
@app.route("/add_questions")
def add_questions():
    main_topics=admin.get_main_topics(mysql)
    return render_template("add_questions.html",main_topics=main_topics)

#the /delete_questions_page route shows a available questions titles you have to delete entire topic
@app.route("/delete_questions_page")
def delete_questions_page():
    # titles=admin.get_questions_titles(mysql) #this function get all the topics from the database
    main_topics=admin.get_main_topics(mysql)
    return render_template("delete_questions_page.html",main_topics=main_topics,length=len(main_topics))

#below route is used to delete a quiz questions and scores based on the questions
@app.route("/delete/questions/main_topics/<main_topic>")
def delete_main_topic(main_topic):
    cur=mysql.connection.cursor()
    cur.execute("delete from quiz_questions where main_topic=%s",(main_topic,))
    mysql.connection.commit()
    cur.execute("delete from scores where main_topic=%s",(main_topic,))
    mysql.connection.commit()
    cur.execute("delete from main_topics where main_topics=%s",(main_topic,))
    mysql.connection.commit()
    cur.close()
    return redirect(url_for("delete_questions_page"))

@app.route("/delete/questions/<main_topic>/<sub_topic>")
def delete_sub_topic(main_topic,sub_topic):
    cur=mysql.connection.cursor()
    cur.execute("delete from quiz_questions where main_topic=%s and sub_topic=%s",(main_topic,sub_topic))
    mysql.connection.commit()
    cur.execute("delete from scores where main_topic=%s and sub_topic=%s",(main_topic,sub_topic))
    mysql.connection.commit()
    cur.close()
    return redirect(url_for("sub_topics",main_topic=main_topic))

@app.route("/sub_topics/<main_topic>")
def sub_topics(main_topic):
    sub_topics=admin.get_sub_topics(mysql,main_topic)
    return render_template("delete_sub_topics.html",main_topic=main_topic,sub_topics=sub_topics,length=len(sub_topics))

@app.route("/add_main_topic",methods=["POST","GET"])
def add_main_topic():
    status=admin.add_main_topic_db(mysql,request)
    main_topics=admin.get_main_topics(mysql)
    if(status):
        return render_template("add_questions.html",success="Main Topic Added",main_topics=main_topics)
    else:
        return render_template("add_questions.html",failed="Main Topic Already Added",main_topics=main_topics)

#the /add_question_db route is used to store questions in database
@app.route("/add_question_db",methods=["POST","GET"])
def add_question_db():
    status=admin.add_question_mysql_db(request,mysql)#add questions into database
    #return success or failed based on status value true or false
    main_topics=admin.get_main_topics(mysql)
    if status:
        return render_template("add_questions.html",success="Question Added Successfully",main_topics=main_topics)
    else:
        return render_template("add_questions.html",failed="Question Added failed",main_topics=main_topics)
    
#this page shows all users scores 
@app.route('/view_scores')
def view_scores():
    scores=admin.get_scores(mysql)#get all users list
    return render_template("admin_scores.html",data=scores,length=len(scores))

#below route delete user from database
@app.route("/delete/<user>")
def delete_user(user):
    #if you want to delete a user then also delete user scores record
    cur=mysql.connection.cursor()
    cur.execute("delete from user_details where email=%s",(user,))
    mysql.connection.commit()
    cur.execute("delete from scores where email=%s",(user,))
    mysql.connection.commit()
    cur.execute("delete from competition_participaters where email=%s",(user,))
    mysql.connection.commit()
    cur.execute("delete from competition_result where email=%s",(user,))
    mysql.connection.commit()
    cur.close()
    return redirect(url_for("view_users"))

#this route for handle competition by admin
@app.route("/competition_control")
def competition_control():
    return render_template("competition_control.html")

@app.route("/competition_control/create")
def competition_control_create():
    return render_template("competition_control_create.html")

@app.route("/competition_create_db",methods=["POST","GET"])
def competition_create():
    # return request.form
    status=admin_competition.competition_create_db(request,mysql)
    if status:
        return render_template("competition_control_create.html",success="Competition Created Successfully")
    else:
        return render_template("competition_control_create.html",failed="Competition Already Created or failed")

@app.route("/competition_control/view")
def competition_control_view():
    competition_details=admin_competition.competition_list(mysql)
    return render_template("competition_control_view.html",length=len(competition_details),data=competition_details)

@app.route("/competition_control/delete/<name>")
def competition_control_delete(name):
    cur=mysql.connection.cursor()
    cur.execute("delete from competition where name=%s",(name,))
    mysql.connection.commit()
    cur.execute("delete from competition_participaters where competition_name=%s",(name,))
    mysql.connection.commit()
    cur.execute("delete from competition_result where competition_name=%s",(name,))
    mysql.connection.commit()
    cur.close()
    return redirect(url_for("competition_control_view"))


@app.route("/competition_control/participaters/<name>")
def competition_control_participanters(name):
    participaters=admin_competition.competition_participaters(mysql,name)
    return render_template("competition_control_participaters.html",length=len(participaters),participaters=participaters)

@app.route("/competition_control/competition_list")
def competition_list():
    competitions=admin_competition.competitions(mysql)
    return render_template("competition_list.html",competitions=competitions,length=len(competitions))

@app.route("/competitions")
def competitions():
    competition_list=admin_competition.competition_details(mysql,session["email"])
    date1=datetime.strftime(datetime.now(ist_offset),"%Y-%m-%dT%H:%M")
    return render_template("competitions.html",data=competition_list,length=len(competition_list),date=datetime.strptime(date1,"%Y-%m-%dT%H:%M"))


@app.route("/competition_register/<name>")
def competition_register(name):
    cur=mysql.connection.cursor()
    cur.execute("select * from competition_participaters where competition_name=%s and email=%s",(name,session["email"]))
    result=cur.fetchall()
    if(len(result)==0):
        cur.execute("insert into competition_participaters(email,competition_name,date) value (%s,%s,%s)",(session["email"],name,datetime.now()))
        mysql.connection.commit()
    cur.close()
    return redirect(url_for("competitions"))

@app.route("/competition_questions/<name>")
def competition_questions(name):
    questions=admin_competition.questions(mysql,name)
    duration=admin_competition.competition_duration(mysql,name)
    session["competition_questions"]=questions
    return render_template("competition_questions.html",questions=session["competition_questions"],competition_name=name,duration=duration,total_questions=len(session["competition_questions"]))

@app.route("/competition_result_validation/<competition_name>",methods=["POST","GET"])
def competition_result_validation(competition_name):
    form_input=get_form_input.input_answer(request.form)#convert user entered data into specific format
    score=validate.score(form_input,session["competition_questions"]) #pass the user entered answer data and questions with answer for validate the answers
    msg=validate.get_msg(score,len(session["competition_questions"]))
    correct_answers=score
    wrong_answers=len(session["competition_questions"])-score
    percentage=(100/len(session["competition_questions"]))*correct_answers
    admin_competition.store_competition_result(session["email"],competition_name,correct_answers,wrong_answers,percentage,len(session["competition_questions"]),mysql)
    return render_template("competition_result.html",score=score,msg=msg,questions=session["competition_questions"],form_input=form_input)#result.html page is used to rectifice the answers
    
@app.route("/competition_result_page")
def competition_result_page():
    scores=admin_competition.get_competiton_result(mysql,session["email"])
    return render_template("competition_result_page.html",length=len(scores),scores=scores)

@app.route("/competition_control/scores")
def competition_control_scores():
    competitions=admin_competition.competitions(mysql)
    # data=admin_competition.competion_scores(mysql)
    return render_template("competition_list.html",length=len(competitions),competitions=competitions,status="score")

@app.route("/competition_control/scores/<competition_name>")
def competition_scores(competition_name):
    scores=admin_competition.competition_scores(mysql,competition_name)
    return render_template("competition_scores.html",data=scores,length=len(scores))

@app.route("/leader_board")
def leader_board():
    data=admin_competition.leader_board(mysql)
    return render_template("leader_board.html",data=data,length=len(data))

@app.route("/forget_password/<role>")
def forget_password(role):
    return render_template("forget_password.html",role=role)
    
@app.route("/otp_creation/<role>",methods=["POST","GET"])
def otp_creation(role):
    receiver_email=request.form.get("email1")
    cur=mysql.connection.cursor()
    if role=="admin":
        cur.execute("select * from admin_details where email=%s",(receiver_email,))
    else:
        cur.execute("select * from user_details where email=%s",(receiver_email,))
    count=cur.fetchone()
    cur.close()
    if count:
        otp=random.randint(111111,999999)
        session["otp"]=otp
        send_email.send_otp(receiver_email,"forget password",otp)
        return render_template("change_forget_password.html",email=receiver_email,role=role)
    else:
        return render_template("forget_password.html",msg="Email not registered",email=receiver_email)

@app.route("/validate_forget_password/<role>/<email>",methods=["POST","GET"])
def validate_forget_password(role,email):
    otp=request.form.get("otp")
    password=request.form.get("password")
    confirm_password=request.form.get("confirm_password")
    if password != confirm_password:
        return render_template("change_forget_password.html",otp=otp,msg="password must be same")
    if str(session["otp"])==otp:
        cur=mysql.connection.cursor()
        if role=="admin":
            cur.execute("update admin_details set password=%s where email=%s",(password,email))
        else:
            cur.execute("update user_details set password=%s where email=%s",(password,email))
        mysql.connection.commit()
        session.pop("otp")
        return redirect(url_for("login"))
    else:
        return render_template("change_forget_password.html",otp=otp,status="invalid Otp")

@app.route("/change_password/<role>")
def change_password(role):
    otp=random.randint(111111,999999)
    session["otp"]=otp
    send_email.send_otp(session["email"],"change password",otp)
    return render_template("change_password.html",email=session["email"],role=role)

@app.route("/validate_change_password/<role>/<email>",methods=["POST","GET"])
def validate_change_password(role,email):
    otp=request.form.get("otp")
    password=request.form.get("password")
    confirm_password=request.form.get("confirm_password")
    if password != confirm_password:
        return render_template("change_password.html",otp=otp,msg="password must be same",role=role,email=email)
    if str(session["otp"])==otp:
        cur=mysql.connection.cursor()
        session.pop("otp")
        if role=="admin":
            cur.execute("update admin_details set password=%s where email=%s",(password,email))
            mysql.connection.commit()
            return redirect(url_for("admin_page"))
        if role=="user":
            cur.execute("update user_details set password=%s where email=%s",(password,email))
            mysql.connection.commit()
            return redirect(url_for("home"))
    else:
        return render_template("change_password.html",otp=otp,status="invalid Otp")
#it is used to logout the user or admin session
@app.route("/logout")
def logout():
    #clear all session values and retur login page
    session.clear()
    return render_template("login.html")

if __name__=="__main__":
    app.run(debug=True)