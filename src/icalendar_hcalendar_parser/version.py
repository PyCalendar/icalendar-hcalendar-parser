# SPDX-FileCopyrightText: 2026 Nicco Kunzmann
#
# SPDX-License-Identifier: GPL-3.0-only

"""Version information on icalendar_hcalendar_parser.

This module provides a stable interface to the generated :file:`_version.py` file.

Version as a string:

.. code-block:: pycon

    >>> from icalendar_hcalendar_parser import version
    >>> version  # doctest: +SKIP
    '7.0.0'

Version as a tuple:

.. code-block:: pycon

    >>> from icalendar_hcalendar_parser import version_tuple
    >>> version_tuple  # doctest: +SKIP
    (7, 0, 0)

"""

try:
    from ._version import __version__, __version_tuple__, version, version_tuple
except ModuleNotFoundError:
    __version__ = version = "0.0.0dev0"
    __version_tuple__ = version_tuple = (0, 0, 0, "dev0")

__all__ = [
    "__version__",
    "__version_tuple__",
    "version",
    "version_tuple",
]
