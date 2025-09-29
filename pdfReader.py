import pathlib

def readPDF(path: pathlib.Path):
    if scrapeRev(path) and scrapePartNumber(path):
        return True


def scrapeRev(path: pathlib.Path):
    return True

def scrapePartNumber(path: pathlib.Path):
    return True