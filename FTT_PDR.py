import datetime
import pymupdf
from typing import Dict, Any
import pathlib


def readFormatDetails(doc: pymupdf.Document) -> Dict[str, Any]:
    """
    Reads the format details from the document's first table. 
    """
    docDetails = doc[0].find_tables().tables[0]
    formatDetails = {}
    docDetailsTable = docDetails.extract()
    formatDetails = {}
    formatDetails['Owner'] = docDetailsTable[0][3]
    formatDetails['Rev'] = docDetailsTable[0][7]
    formatDetails['DocNumber'] = docDetailsTable[1][3]
    formatDetails['RevDate'] = datetime.datetime.strptime(docDetailsTable[1][7], '%m/%d/%Y')
    return formatDetails


def readChangeDetails(doc: pymupdf.Document) -> Dict[str, Any]:
    """
    Reads the change details from the document's second table. 
    """
    changeInfo = doc[0].find_tables().tables[1]
    changeDetailsTable = changeInfo.extract()
    changeDetails = {}
    changeDetails['TaskNumber'] = changeDetailsTable[0][1]
    changeDetails['TaskDescription'] = changeDetailsTable[1][1]
    changeDetails['Customer'] = changeDetailsTable[2][1]
    changeDetails['DrawingNumbers'] = changeDetailsTable[4][0].split('\n')
    changeDetails['DrawingRevisions'] = changeDetailsTable[4][1].split('\n')
    changeDetails['DrawingTitles'] = changeDetailsTable[4][2].split('\n')
    changeDetails['DrawingQcLevels'] = changeDetailsTable[4][7].split('\n')
    return changeDetails

def readPDR(fn: pathlib.Path) -> Dict[str, Any]:
    doc = pymupdf.open(fn)
    formatDetails = readFormatDetails(doc)
    changeDetails = readChangeDetails(doc)
    return formatDetails, changeDetails