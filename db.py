# from flask_mysqldb import MySQL 
# app.config['MYSQL_HOST']=os.getenv("host")
# app.config['MYSQL_USER']=os.getenv("user")
# app.config['MYSQL_PASSWORD']=os.getenv("password")
# app.config['MYSQL_DB']=os.getenv("database")
# mysql=MySQL(app)

# cur=mysql.connection.cursor()
# cur.execute("create table admin_details(first_name varchar(20),last_name varchar(20),mobile_no varchar(10),email varchar(20) primary key,password varchar(20))")

# cur.execute("insert into admin_details(first_name,last_name,mobile_no,email,password) values('annamalai','university','123456789','karthiquizapplication@gmail.com','Quiz2005')")
# mysql.connection.commit()

# cur.execute("create table user_details(first_name varchar(20),last_name varchar(20),mobile_no varchar(10),email varchar(40) primary key,password varchar(20))")

# cur.execute("create table scores(email varchar(30),main_topic varchar(20),sub_topic varchar(20),time varchar(20),date varchar(10),score int,number_of_questions int)")

# cur.execute("create table quiz_questions(main_topic varchar(30),sub_topic varchar(30),questions longtext)")

# cur.execute("create table competition(name varchar(30),topic varchar(20),registration_starting datetime,registration_ending datetime,competition_starting datetime,competition_ending datetime,competition_duration int,number_of_questions int,question longtext)")

# cur.execute("create table competition_participaters(email varchar(30),competition_name varchar(30),date datetime)")

# cur.execute("create table competition_result(competition_name varchar(30),name varchar(30),email varchar(30),mobile varchar(10),total_questions int(3),correct_answers int(3),wrong_answers int(3),percentage float(4))")

# cur.execute("create table main_topics(main_topics varchar(20))")
