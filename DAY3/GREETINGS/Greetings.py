import datetime as dt
def say_hello(name):
    current_hour=dt.datetime.now().hour

    if current_hour<12:
        greetings="GOOD MORNING"
    elif 12<=current_hour<17:
        greetings="GOOD AFTERNOON"
    else:
        greetings="GOOD EVENING"

    print(f"{greetings},{name}!")