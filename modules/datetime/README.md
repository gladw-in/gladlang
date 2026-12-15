# datetime

Dates and times. A date-time is a dictionary with `year`, `month`, `day`, `hour`, `minute` and `second`, and no function changes the one you give it.

## functions

- `datetime_is_leap(year)`: Says TRUE if the year is a leap year.
- `datetime_days_in_month(year, month)`: Gives how many days the month has in that year.
- `datetime_make(year, month, day, hour, minute, second)`: Makes a date-time from year, month, day, hour, minute and second.
- `datetime_date(year, month, day)`: Makes a date-time for midnight of that day.
- `datetime_is_valid(dt)`: Says TRUE if the value is a real date-time.
- `datetime_to_timestamp(dt)`: Gives the seconds since 1970-01-01 (the date-time is taken as UTC).
- `datetime_from_timestamp(ts)`: Makes a UTC date-time from seconds since 1970-01-01.
- `datetime_now()`: Gives the current date and time in UTC.
- `datetime_now_local()`: Gives the current date and time on this computer (local time).
- `datetime_utc_offset()`: Gives the number of seconds that the local clock is ahead of UTC (negative if it is behind).
- `datetime_weekday(dt)`: Gives the day of the week: 0 is Monday and 6 is Sunday.
- `datetime_yearday(dt)`: Gives the day number in the year, from 1 to 366.
- `datetime_iso_week(dt)`: Gives [iso year, iso week, iso weekday].
- `datetime_month_name(month)`: Gives the English name of the month (1 to 12).
- `datetime_day_name(weekday)`: Gives the English name of the weekday (0 is Monday).
- `datetime_add_seconds(dt, n)`: Gives a new date-time with n seconds added.
- `datetime_add_minutes(dt, n)`: Gives a new date-time with n minutes added.
- `datetime_add_hours(dt, n)`: Gives a new date-time with n hours added.
- `datetime_add_days(dt, n)`: Gives a new date-time with n days added.
- `datetime_add_months(dt, n)`: Gives a new date-time with n months added. If the day does not exist, it uses the last day of the month.
- `datetime_add_years(dt, n)`: Gives a new date-time with n years added.
- `datetime_diff_seconds(a, b)`: Gives a minus b in seconds.
- `datetime_diff_days(a, b)`: Gives the whole days from b to a. The time of day is ignored.
- `datetime_compare(a, b)`: Gives -1 if a is before b, 0 if the same, 1 if a is after b.
- `datetime_to_iso(dt)`: Gives the date-time as text like "2024-03-05T14:30:00".
- `datetime_format(dt, fmt)`: Gives the date-time as text using a format like "%Y-%m-%d".
- `datetime_parse_iso(text)`: Reads ISO text like "2024-03-05T14:30:00" and gives a date-time.
- `datetime_parse(text, fmt)`: Reads text using a format like "%Y-%m-%d" and gives a date-time.
- `datetime_duration(seconds)`: Splits a number of seconds into days, hours, minutes and seconds.
- `datetime_format_duration(seconds)`: Gives seconds as text like "2d 03:04:05".
