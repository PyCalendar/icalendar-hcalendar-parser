# hcalendar adapter for icalendar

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

Data can be provided as bytes or string.
Here, we open the example file and read the content.

```python
url = "https://"
```

[hCalendar-format]: https://microformats.org/wiki/hcalendar
[PyPI]: https://pypi.org/project/icalendar-hcalendar-parser/
