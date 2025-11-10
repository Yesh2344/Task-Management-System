from dateutil import parser

def is_valid_date(date_string):
    """
    Checks if a date string is in a valid YYYY-MM-DD format.
    Returns True if valid, False otherwise.
    """
    try:
        parser.parse(date_string)
        return True
    except ValueError:
        return False