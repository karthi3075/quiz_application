def input_answer(input_form):
    #create the dictionary with question number and answer
    get_answer={}
    for q_no in input_form:
        get_answer[int(q_no)]=input_form.get(q_no)   
    return get_answer
    