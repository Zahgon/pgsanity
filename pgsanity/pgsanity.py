#!/usr/bin/env python

import argparse
import sys

from pgsanity import ecpg, sqlprep


def get_config(argv=sys.argv[1:]):
    pass


def check_file(filename=None, show_filename=False, add_semicolon=False):
    """
    Check whether an input file is valid PostgreSQL. If no filename is
    passed, STDIN is checked.

    Returns a status code: 0 if the input is valid, 1 if invalid.
    """
    pass


def check_string(sql_string, add_semicolon=False):
    """
    Check whether a string is valid PostgreSQL. Returns a boolean
    indicating validity and a message from ecpg, which will be an
    empty string if the input was valid, or a description of the
    problem otherwise.
    """
    pass


def check_files(files, add_semicolon=False):
    pass


def main():
    pass


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        pass
