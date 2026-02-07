// function question_validation() {
//     const form = document.getElementById("quiz_form")
//     const radios = form.querySelectorAll("input[type='radio']")
//     const groups = {}
//     radios.forEach(radio => {
//         groups[radio.name] = true
//     })
//     for(let group_name in groups) {
//         const checked = form.querySelector(`input[name="${group_name}]:checked`)
//         if (!checked) {
//             alert(`please select ${group_name}`)
//         }
//     }
// }
function question_validation(event) {
    // clearInterval(timer);
    let total_questions=Number(document.getElementById("total_questions").textContent)
    let ele = []
    let values = []
    for (let i = 0; i < total_questions; i++) {
        values[i] = false
    }
    for (let i = 0; i < total_questions; i++) {
        ele[i] = document.getElementsByName(`${i + 1}`)
        ele[i].forEach(radio => {
            if (radio.checked) {
                values[i] = true
            }
        })
    }
    for (let i = 0; i < total_questions; i++) {
        if(!values[i])
        {
            event.preventDefault()
            alert("please answer all the questions")
            break
        }
    }
}
