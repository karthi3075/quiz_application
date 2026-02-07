let seconds = document.getElementById("seconds")
let minutes = document.getElementById("minutes")
let quiz_form = document.getElementById("quiz_form")
let duration_minutes = Number(minutes.textContent)
let duration_seconds = 0
let timer=setInterval(() => {
    if (duration_seconds == 0) {
        duration_minutes--;
        if (duration_minutes < 10) {
            minutes.textContent = "0" + duration_minutes;
        }
        else {
            minutes.textContent = duration_minutes;
        }
        duration_seconds = 60;
    }
    duration_seconds--;
    if (duration_seconds < 10) {
        seconds.textContent = "0" + duration_seconds;
    }
    else {
        seconds.textContent = duration_seconds;
    }
    if(duration_minutes==0 && duration_seconds==0)
    {
        clearInterval(timer)
        alert("time finished for the quiz")
        quiz_form.submit()
    }

}, 1000)