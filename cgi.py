# Temporary cgi patch for Python 3.13
def parse_header(line):
    return line, {}

def escape(s, quote=None):
    return s
