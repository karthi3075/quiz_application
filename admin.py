import json
def get_users(mysql): #get the user details from database and return to the route as a list
    cur=mysql.connection.cursor()
    cur.execute("select first_name,last_name,email,mobile_no from user_details")
    users=cur.fetchall()
    cur.close()
    return list(users)

def add_main_topic_db(mysql,request):
    main_topic=request.form.get("main_topic").lower()
    main_topic=main_topic.strip()
    cur=mysql.connection.cursor()
    cur.execute("select * from main_topics")
    result=cur.fetchall()
    main_topics=[i[0] for i in result]
    if main_topic in main_topics:
        cur.close()
        return False
    else:
        cur.execute("insert into main_topics(main_topics) values (%s)",(main_topic,))
        mysql.connection.commit()
        cur.close()
        return True

def add_question_mysql_db(request,mysql):
    file=request.files["file1"] #get the json file from add questions page
    sub_topic=request.form.get("sub_topic").lower() #get the tile for the quiz as lower case
    sub_topic=sub_topic.strip()
    main_topic=request.form.get("main_topic")

    if file.filename.endswith(".json"):#check it is a json file 
        data=json.load(file)#load the data from json file
        #check the title is already in the database if the title is available then append the json file to existed file
        #otherwise add a json file to database
        cur=mysql.connection.cursor()
        #select the titles from database
        cur.execute("select main_topic from quiz_questions")
        topics=cur.fetchall()
        main_topics=[i[0] for i in topics]
        # sub_topics=[i[0] for i in topics] #convert tiles as a string
        cur.execute("select sub_topic from quiz_questions where main_topic=%s",(main_topic,))
        topics=cur.fetchall()
        sub_topics=[i[0] for i in topics]
        if main_topic in main_topics and sub_topic in sub_topics:
            #title is availabel then get the existing questions from database and append new questions and store
            cur.execute("select questions from quiz_questions where main_topic=%s and sub_topic=%s",(main_topic,sub_topic))
            existing_questions=cur.fetchall()
            # return f"{existing_questions[0][0]}"
            existing_data=json.loads(existing_questions[0])
            # return existing_data  
            for i in data:
                existing_data.append(i)
            cur.execute("update quiz_questions set questions=%s where main_topic=%s and sub_topic=%s",(json.dumps(existing_data),main_topic,sub_topic))
            mysql.connection.commit()
        else:
            #title is not available then insert the data into database
            cur.execute("insert into quiz_questions (main_topic,sub_topic,questions) values (%s,%s,%s)",(main_topic,sub_topic,json.dumps(data)))
            mysql.connection.commit()
        cur.close()
        return True
    else:
        return False

def get_main_topics(mysql):
    cur=mysql.connection.cursor()
    cur.execute("select main_topics from main_topics")
    main_topics=cur.fetchall()
    cur.close()
    topics=[i[0] for i in main_topics]
    return topics


def get_sub_topics(mysql,main_topic):
    cur=mysql.connection.cursor()
    cur.execute("select sub_topic from quiz_questions where main_topic=%s",(main_topic,))
    main_topics=cur.fetchall()
    cur.close()
    topics=[i[0] for i in main_topics]
    return topics

#the below function is used to get the list of quiz titles from database
def get_questions_titles(mysql):
    cur=mysql.connection.cursor()
    cur.execute("select title from quiz_questions")
    quiz_titles=cur.fetchall()
    cur.close()
    titles=[i[0] for i in quiz_titles]
    return titles

#the below functions is used to get the entire users scores data from the database
def get_scores(mysql):
    cur=mysql.connection.cursor()
    cur.execute("select email,main_topic,sub_topic,date,time,score,number_of_questions from scores order by date desc, time desc")
    scores=cur.fetchall()
    cur.close()
    #convert database returned tuple values into list of dictionary
    scores_list=[]
    for i in scores:
        total_scores={"email":i[0],"main_topic":i[1],"sub_topic":i[2],"date":i[3],"time":i[4],"score":i[5],"number_of_questions":i[6]}
        scores_list.append(total_scores)
    return scores_list

