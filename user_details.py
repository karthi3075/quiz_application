def validate_inputs(inputs):#the form inputs are received in inputs variable
    result={}
    result=dict(inputs)
    #if user entered password and confirm-password are same then store password to the dictionary and remove password and re-password from the form inputs dictionary
    #if passwords are same it return dictionary with password key otherwise return dictionary without password key
    if(inputs["password1"]==inputs["password2"]):
        result["password"]=inputs["password1"]
        result.pop("password1")
        result.pop("password2")
        return result
    else:
        return result

def register_user(data,mysql):
    cur=mysql.connection.cursor() #create a cursor 
    #check the email id is already register in the application so select data from database based on email
    count=cur.execute("select email from user_details where email=%s",(data["email1"],))
    # mysql.connection.commit()
    #email already availabel then return data with already a user msg 
    if count>0:
        data.pop("password") #remove the password key for security purpose
        data["msg"]="Already a User"
        return data
    #email not available in database then store the user details in database
    cur.execute("insert into user_details(first_name,last_name,mobile_no,email,password) values(%s,%s,%s,%s,%s)",(data["first_name"],data["last_name"],data["mobile_no"],data["email1"],data["password"]))
    mysql.connection.commit()
    cur.close()
    data.pop("password")
    #after insert user data then return msg user regstered successfully
    data["msg"]="User Registered Successfully"
    return data

def user_details(username,password,mysql,role):
    cur=mysql.connection.cursor()
    #check the role it is user then check the data is available in user_details table in mysql database
    #otherwise check it is available in admin_details table
    if role=="user":
        count=cur.execute("select email,password from user_details where email=%s and password=%s",(username,password))
    else:
        count=cur.execute("select email,password from admin_details where email=%s and password=%s",(username,password))
    data=cur.fetchone() #after execute the query the data is fetched from the cursor
    cur.close()
    #count >0 means the user is available in the table
    if count>0:
        if(data[0]==username and data[1]==password): #check the user entered username and password are correct
            return True
        else:
            return False
    return False

#the below function is used to get the username from the database based on email for display name in navbar
def find_username(username,mysql,role):
    cur=mysql.connection.cursor()
    if role=="user":
        count=cur.execute("select first_name,last_name from user_details where email=%s",(username,))
    else:
        count=cur.execute("select first_name,last_name from admin_details where email=%s",(username,))
    name=cur.fetchone()
    cur.close()
    return name[0]+" "+name[1]#it return firstname+lastname


# def find_topics(mysql):
#     cur=mysql.connection.cursor()
#     cur.execute("select title from quiz_questions")
#     titles=cur.fetchall()
#     cur.close()
#     titles=[i[0] for i in titles] #convert database returned tuple elements to list
#     return titles

def store_score_db(email,main_topic,sub_topic,date,time,score,number_of_questions,mysql):
    cur=mysql.connection.cursor()
    
    count=cur.execute("select * from scores where email=%s and main_topic=%s and sub_topic=%s",(email,main_topic,sub_topic))
    if count<1:
        #only store maximum 10 records for each user if the user stores 11th record then the 1st record is deleted and 11th record is inserted in database
        count=cur.execute("select * from scores where email=%s",(email,))
        if count>=10:
            cur.execute("delete from scores where email=%s order by date,time limit %s",(email,1))
            mysql.connection.commit()
        cur.execute("insert into scores(email,main_topic,sub_topic,date,time,score,number_of_questions) values(%s,%s,%s,%s,%s,%s,%s)",(email,main_topic,sub_topic,date,time,score,number_of_questions))
        mysql.connection.commit()
        return True
    else:
        return False
    cur.close()

def get_scores(email,mysql): #this functions return scores list of the user
    cur=mysql.connection.cursor()
    cur.execute("select main_topic,sub_topic,date,time,score,number_of_questions from scores where email=%s order by date desc, time desc",(email,))
    scores=cur.fetchall()
    cur.close()
    scores_list=[]
    #each record of the user score is stored in a list in dictionary format
    for i in scores:
        total_scores={"main_topic":i[0],"sub_topic":i[1],"date":i[2],"time":i[3],"score":i[4],"number_of_questions":i[5]}
        scores_list.append(total_scores)
    return scores_list