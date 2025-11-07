# Weekday Finder

A simple Python program that determines the day of the week for any given date.

## Description

This program contains a `get_weekday()` function that takes a date string in "YYYY-MM-DD" format and returns the corresponding day of the week as a string (e.g., "Monday", "Tuesday", etc.).

## Features

- Accepts dates in ISO format (YYYY-MM-DD)
- Works with dates from any year (past, present, or future)
- Returns human-readable day names
- Uses Python's built-in `calendar` module for accurate calculations

## Usage

```python
from calendar import *

# Import or copy the get_weekday function
def get_weekday(date_string):
    year, month, day = map(int, date_string.split('-'))
    weekday_index = weekday(year, month, day)
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    return days[weekday_index]

# Example usage
print(get_weekday("2025-11-06"))  # Output: Thursday
print(get_weekday("1999-12-31"))  # Output: Friday
print(get_weekday("2112-12-21"))  # Output: Wednesday
```

## Running the Program

1. Make sure you have Python installed on your system
2. Navigate to the project directory
3. Run the program:

```bash
python3 app.py
```

## Example Output

The program includes several test cases that demonstrate its functionality:

- `2025-11-06` → Thursday
- `1999-12-31` → Friday  
- `1111-11-11` → Saturday
- `2112-12-21` → Wednesday
- `2345-10-01` → Monday

## Requirements

- Python 3.x
- No external dependencies (uses built-in `calendar` module)

## How It Works

1. **Input Parsing**: The function splits the input date string by '-' to extract year, month, and day
2. **Weekday Calculation**: Uses `calendar.weekday()` which returns an integer (0-6) representing the day of the week
3. **Day Mapping**: Maps the numeric index to the corresponding day name using a predefined list

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.