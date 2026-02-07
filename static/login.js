let btn1=document.getElementById("btn1");
let btn2=document.getElementById("btn2");
let form1=document.getElementById("form1");
let msg=document.getElementById("msg");
let create_account=document.getElementById("create_account");
let forget_password=document.getElementById("forget_password");
function btn1_clicked(event)
{
    event.preventDefault();
    btn2.classList.remove("active")
    btn1.classList.add("active")
    create_account.style.display="block"
    form1.action="/validate1"
    forget_password.href="/forget_password/user"
    msg.style.display="none"
}
function btn2_clicked(event)
{
    event.preventDefault();
    btn1.classList.remove("active")
    btn2.classList.add("active")
    create_account.style.display="none"
    form1.action="/check_admin"
    forget_password.href="/forget_password/admin"
    msg.style.display="none"
}