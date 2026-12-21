from datetime import datetime

# def is_valid_iso_timestamp1(value):

#     try:
#         datetime.fromisoformat(value)
#         return True
#     except:
#         return False


def is_valid_iso_timestamp(value):

    if not isinstance(value , str):
        return False

    try:
        parsed = datetime.strptime(value, "%Y-%m-%d %H:%M:%S")
        return parsed.strftime("%Y-%m-%d %H:%M:%S") == value
    except(ValueError, TypeError) :
        return False


 