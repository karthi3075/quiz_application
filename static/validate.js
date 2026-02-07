function validate() {
    let forms = document.querySelectorAll(".need_validation");
    Array.from(forms).forEach(form => {
        form.addEventListener("submit", event => {
            if (!form.checkValidity()) {
                event.preventDefault()
                event.stopPropagation()
            }
        })
        form.classList.add("was-validated")
    })
}

function validate1() {
    let forms = document.querySelectorAll(".need_validation1");
    Array.from(forms).forEach(form => {
        form.addEventListener("submit", event => {
            if (!form.checkValidity()) {
                event.preventDefault()
                event.stopPropagation()
            }
        })
        form.classList.add("was-validated")
    })
}
