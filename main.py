from pyscript import when, display, document

@when("click", "#submit-btn")
def show_message(event):
    name = document.querySelector("#name").value
    age = document.querySelector("#age").value
    school = document.querySelector("#school").value
    motto = document.querySelector("#motto").value

    # Clear the output div first
    document.querySelector("#output").innerText = ""

    # Multiline message using input values
    message = f""" 🚀 Student Profile
    Name   : {name}
    Age    : {age}
    School : {school}
    Motto  : {motto}

    🌙 Notes:
    {name} is currently {age} years old and studies at {school}. {name}'s motto in life is {motto}
    This information was gathered through input fields and displayed using
    a multiline string in Python via PyScript. Imagine doing all this at {age} years old.
    """

    display(message, target="output")



