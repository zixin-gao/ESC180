
def next_day(y, m, d):
    """
    input: 3 integers, representing year, month, day
    output: the next date (printed)
    """
    global max_days_in_month

    if (d + 1) <= max_days_in_month:
        d += 1
    else:   # update months
        if m == 12:
            m = 1
            y += 1
        else:
            pass 

def max_days(y, m):
    """
    input: year, month - both integers
    output: max days
    """
    global max_days_in_month 

    max_days_in_month = 0

    odd_month = [1, 3, 5, 7, 9, 10, 12] # months with 31 days
    even_month = [4, 6, 8, 11] # months with 30 days

    # determining the days in the months
    if m in odd_month:
        max_days_in_month = 31
    elif m in even_month:
        max_days_in_month = 30
    else:   # feburary
        # determine whether leap or not leap year
        if y % 100 == 0:  # centurial years test
            if y % 400 == 0:    # a leap year
                max_days_in_month = 29
            else:   # not a leap year
                max_days_in_month = 28   
        else:   # other years test
            if y % 4 == 0:  # a leap year
                max_days_in_month = 29
            else:   # not a leap year
                max_days_in_month = 28 
    

next_day(2011, 3, 22)