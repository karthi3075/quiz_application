<?php
    $con=mysqli_connect("localhost","root","");
    $db=mysqli_query($con,"create database quiz");
    if($db)
    {
        echo "database created successfully<br>";
    }
    else{
        echo "database not created<br>";
    }
    $con=mysqli_connect("localhost","root","","quiz");
    $query="create table admin_details(first_name varchar(20),last_name varchar(20),mobile_no varchar(10),email varchar(20) primary key,password varchar(20))";
    $result=mysqli_query($con,$query);
    if($result)
    {
        echo "admin table created successfully<br>";
    }
    else{
        echo "admin table not created<br>";
    }
    $query="insert into admin_details(first_name,last_name,mobile_no,email,password) values('annamalai','university','1234567890','annamalai@gmail.com','university')";
    $result=mysqli_query($con,$query);
    if($result)
    {
        echo "admin details inserted successfully<br>";
    }
    else{
        echo "admin details not inserted<br>";
    }
    $query="create table user_details(first_name varchar(20),last_name varchar(20),mobile_no varchar(10),email varchar(20) primary key,password varchar(20))";
    $result=mysqli_query($con,$query);
    if($result)
    {
        echo "user table created successfully<br>";
    }
    else{
        echo "user table not created<br>";
    }
    $query="create table scores(email varchar(30),main_topic varchar(20),sub_topic varchar(20),time varchar(20),date varchar(10),score int,number_of_questions int)";
    $result=mysqli_query($con,$query);
    if($result)
    {
        echo "scores table created successfully<br>";
    }
    else{
        echo "scores table not created<br>";
    }
     $query="create table quiz_questions(main_topic varchar(30),sub_topic varchar(30),questions longtext)";
    $result=mysqli_query($con,$query);
    if($result)
    {
        echo "quiz_questions table created successfully<br>";
    }
    else{
        echo "quiz_questions table not created<br>";
    }
    $query="create table competition(name varchar(30),topic varchar(20),registration_starting datetime,registration_ending datetime,competition_starting datetime,competition_ending datetime,competition_duration int,number_of_questions int,question longtext)";
    $result=mysqli_query($con,$query);
    if($result)
    {
        echo "competition table created successfully<br>";
    }
    else{
        echo "competition table not created<br>";
    }

    $query="create table competition_participaters(email varchar(30),competition_name varchar(30),date datetime)";
    $result=mysqli_query($con,$query);
    if($result)
    {
        echo "competition participaters table created successfully<br>";
    }
    else{
        echo "competition participaters table not created<br>";
    }
   
    $query="create table competition_result(competition_name varchar(30),name varchar(30),email varchar(30),mobile varchar(10),total_questions int(3),correct_answers int(3),wrong_answers int(3),percentage float(4))";
    $result=mysqli_query($con,$query);
    if($result)
    {
        echo "competition result table created successfully<br>";
    }
    else{
        echo "competition result table not created<br>";
    }

    $query="create table main_topics(main_topics varchar(20))";
    $result=mysqli_query($con,$query);
    if($result)
    {
        echo "main topics table created successfully<br>";
    }
    else{
        echo "main topics table not created<br>";
    }
    
    mysqli_close($con)
?>