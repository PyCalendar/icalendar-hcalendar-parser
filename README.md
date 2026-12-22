# hcalendar parser adapter for icalendar

This is an adapter for icalendar to parse the [hCalendar format][hCalendar-format].

## Dependencies

- [icalendar](https://pypi.org/project/icalendar/) - the object model
- [python-hcalendar](https://pypi.org/project/python-hcalendar/) - the parser

## Installation

You can install this library from [PyPI].

```sh
python3 -m pip install icalendar-hcalendar-parser
```

## Usage

Data can be provided as bytes, string or file.
Here, we open the example file and read the content.

```python
from urllib.request import urlopen
from icalendar_hcalendar_parser import parse

# retrieve an example calendar file
url = "https://raw.githubusercontent.com/PyCalendar/icalendar-hcalendar-parser/refs/heads/main/example.html"
file = urlopen(url)

# convert it to a calendar
calendar = parse(file)

# print the calendar as ICS
print(calendar.to_ical().decode())
```

[hCalendar-format]: https://microformats.org/wiki/hcalendar
[PyPI]: https://pypi.org/project/icalendar-hcalendar-parser/
