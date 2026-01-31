def second_to_time_calculator(input_second):
    try:
        input_second = int(input("enter a number between 0 and 86400 for value of second:"))
        if 0 <= input_second <= 86400:
            hour = input_second // 3600
            minute = (input_second - (hour * 3600)) // 60
            seconds = (input_second - (hour * 3600)) % 60
            if hour < 12:
                am_or_pm = "AM"
                print(hour, " ", minute, " ", seconds, " ", am_or_pm)
            else:
                hour = hour - 12
                am_or_pm = "PM"
                print(hour, " ", minute, " ", seconds, " ", am_or_pm)
        else:
            print("invalid input, input should be between 0 ~ 86400")
    except ValueError:
        print("wrong data type, try again")

input_second = 0
second_to_time_calculator(input_second)