try:
    from cStringIO import StringIO
except ImportError:
    from io import StringIO


def prepare_sql(sql, add_semicolon=False):
    pass


def split_sql(sql):
    """generate hunks of SQL that are between the bookends
    return: tuple of beginning bookend, closing bookend, and contents
      note: beginning & end of string are returned as None"""
    pass


def get_next_occurence(haystack, offset, needles):
    """find next occurence of one of the needles in the haystack
    return: tuple of (index, needle found)
        or: None if no needle was found"""
    pass
