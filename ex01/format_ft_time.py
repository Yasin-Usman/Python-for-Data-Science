import time
from datetime import datetime

# time.time() returns the number of seconds since the epoch (Jan 1, 1970).
seconds = time.time()

# First line:
#   {seconds:,.4f}  -> comma thousand separators AND 4 decimal places
#   {seconds:.2e}   -> scientific notation with 2 decimals (e.g. 1.67e+09)
print(f"Seconds since January 1, 1970: {seconds:,.4f} "
      f"or {seconds:.2e} in scientific notation")

# Second line: today's date formatted like "Oct 21 2022".
#   %b = short month name, %d = day, %Y = full year
print(f"{datetime.now():%b %d %Y}")
