from calendar import *

def get_weekday(date_string):
    """
    Returns the day of the week for a given date string in YYYY-MM-DD format.
    
    Args:
        date_string (str): Date in format "YYYY-MM-DD"
    
    Returns:
        str: Day of the week (e.g., "Monday", "Tuesday", etc.)
    """
    year, month, day = map(int, date_string.split('-'))
    weekday_index = weekday(year, month, day)
    
    # weekday() returns 0 for Monday, 1 for Tuesday, etc.
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    return days[weekday_index]

get_weekday("2025-11-06") #returns "Thursday"
get_weekday("1999-12-31") #returns "Friday"
get_weekday("1111-11-11") #returns "Saturday"
get_weekday("2112-12-21") #returns "Wednesday"
get_weekday("2345-10-01") #returns "Monday"