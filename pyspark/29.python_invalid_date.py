
#!/bin/python3

# ============================================================
# PROBLEM STATEMENT:
# ============================================================
# Create a function extract_datetime(dateTimeString) that
# extracts year, month, day, hour, minute and second.
#
# Supported date formats:
# 1. YYYY-MM-DD HH:mm:ss
# 2. YYYY/MM/DD HH:mm:ss
# 3. DD Month YYYY HH:mm:ss
#
# Month name should be case-insensitive and returned as
# a numeric value (January = 1, February = 2).
#
# Raise:
# InvalidDateFormat for invalid format or date/time.
# InvalidMonthName for an invalid month name.
#
# ============================================================
# APPROACH:
# ============================================================
# 1. Use regex to identify the input format.
# 2. Use datetime.strptime() to parse the date.
# 3. Extract year, month, day, hour, minute and second.
# 4. Use custom exceptions to handle invalid inputs.
# 5. Return the formatted result.
#
# ============================================================
# CUSTOM EXCEPTIONS:
# ============================================================

import re
from datetime import datetime

class InvalidDateFormat(Exception):
    def __init__(self, message="Invalid date format"):
        super().__init__(message)

class InvalidMonthName(Exception):
    def __init__(self, message="Invalid month name"):
        super().__init__(message)


# ============================================================
# SOLUTION:
# ============================================================

def extract_datetime(dateTimeString):

    formats = [
        (r'\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}',
         '%Y-%m-%d %H:%M:%S'),

        (r'\d{4}/\d{2}/\d{2} \d{2}:\d{2}:\d{2}',
         '%Y/%m/%d %H:%M:%S'),

        (r'\d{2} [A-Za-z]+ \d{4} \d{2}:\d{2}:\d{2}',
         '%d %B %Y %H:%M:%S')
    ]

    for pattern, date_format in formats:

        if re.fullmatch(pattern, dateTimeString):

            try:
                dt = datetime.strptime(dateTimeString, date_format)

                return (
                    f"Year: {dt.year}, Month: {dt.month}, "
                    f"Day: {dt.day}, Hour: {dt.hour}, "
                    f"Minute: {dt.minute}, Second: {dt.second}"
                )

            except ValueError:

                if date_format == '%d %B %Y %H:%M:%S':
                    month = dateTimeString.split()[1]

                    try:
                        datetime.strptime(month.capitalize(), '%B')
                    except ValueError:
                        raise InvalidMonthName()

                raise InvalidDateFormat()

    raise InvalidDateFormat()


# ============================================================
# SAMPLE INPUTS:
# ============================================================
# 2024-02-21 12:30:45
# 2024/03/15 14:25:30
# 21 February 2024 12:30:45
# 05 JANUARY 2024 09:15:20
# 21 Foo 2024 12:30:45
# 2024-02-30 12:30:45
# Invalid Input
#
# ============================================================
# MAIN BLOCK: RUN TEST CASES
# ============================================================

if __name__ == '__main__':

    test_inputs = [
        "2024-02-21 12:30:45",
        "2024/03/15 14:25:30",
        "21 February 2024 12:30:45",
        "05 JANUARY 2024 09:15:20",
        "21 Foo 2024 12:30:45",
        "2024-02-30 12:30:45",
        "Invalid Input"
    ]

    for value in test_inputs:
        try:
            print("Input:", value)
            print("Output:", extract_datetime(value))

        except (InvalidDateFormat, InvalidMonthName) as e:
            print("Error:", type(e).__name__, "-", e)

        print("-" * 40)


# ============================================================
# EXPECTED OUTPUT:
# ============================================================
# Input: 2024-02-21 12:30:45
# Year: 2024, Month: 2, Day: 21, Hour: 12,
# Minute: 30, Second: 45
#
# Input: 2024/03/15 14:25:30
# Year: 2024, Month: 3, Day: 15, Hour: 14,
# Minute: 25, Second: 30
#
# Input: 21 February 2024 12:30:45
# Year: 2024, Month: 2, Day: 21, Hour: 12,
# Minute: 30, Second: 45
#
# Input: 05 JANUARY 2024 09:15:20
# Year: 2024, Month: 1, Day: 5, Hour: 9,
# Minute: 15, Second: 20
#
# Input: 21 Foo 2024 12:30:45
# InvalidMonthName
#
# Input: 2024-02-30 12:30:45
# InvalidDateFormat
#
# Input: Invalid Input
# InvalidDateFormat
#
# ============================================================
# OUTPUT EXPLANATION:
# ============================================================
# datetime.strptime() converts the input string into
# a Python datetime object.
#
# dt.year   -> Extracts year.
# dt.month  -> Extracts numeric month.
# dt.day    -> Extracts day.
# dt.hour   -> Extracts hour.
# dt.minute -> Extracts minute.
# dt.second -> Extracts second.
#
# re.fullmatch() checks whether the complete input
# matches one of the supported formats.
#
# Custom exceptions handle invalid month names and
# invalid date/time values.
#
# ============================================================