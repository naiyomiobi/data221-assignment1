#question 7: time conversion function

def convertSeconds(secondsSinceMidnight):
    if not isinstance(secondsSinceMidnight, int) or secondsSinceMidnight < 0 or secondsSinceMidnight >= 86400:
        return "Invalid number of seconds."

    hours = secondsSinceMidnight // 3600
    minutes = (secondsSinceMidnight % 3600) // 60
    seconds = secondsSinceMidnight % 60

    if hours >= 12:
        period = "PM"
    else:
        period = "AM"

    hours = hours % 12
    if hours == 0:
        hours = 12

    return f"{hours} {minutes} {seconds} {period}"


print(convertSeconds(19067))
