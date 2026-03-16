from pyscript import document


def createAccount(event):


    user_input = document.getElementById("user_name").value.strip()
    pass_input = document.getElementById("user_pass").value.strip()


    message = document.getElementById("account_msg")


    if user_input == "" or pass_input == "":
        message.innerText = "Please complete all fields."


    elif len(user_input) < 7:
        message.innerText = "Username must contain at least 7 characters."


    elif len(pass_input) < 10:
        message.innerText = "Password must be at least 10 characters long."


    else:
        contains_letter = False
        contains_number = False


        for character in pass_input:


            if ('a' <= character <= 'z') or ('A' <= character <= 'Z'):
                contains_letter = True


            if '0' <= character <= '9':
                contains_number = True


        if not contains_letter:
            message.innerText = "Password must include at least one letter."


        elif not contains_number:
            message.innerText = "Password must include at least one number."


        else:
            message.innerText = "Account successfully created!"

