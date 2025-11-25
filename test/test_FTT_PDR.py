import pathlib
import pytest
import FTT_PDR
import pymupdf
import datetime

def test_simpleExampleRead():
    simpleExample = pathlib.Path(r'test\Resources\PDR_BS03800107_0A.pdf')
    doc = pymupdf.open(simpleExample)
    
    expectedFormatDetails = {
        'Owner': 'J. Blazas',
        'Rev': 'D',
        'DocNumber': 'CD08.3-002-01PDCR',
        'RevDate': datetime.datetime(2025, 5, 19, 0, 0)
    }

    testResult = FTT_PDR.readFormatDetails(doc)
    assert testResult == expectedFormatDetails

    expectedChangeDetails = {
        'TaskNumber': 'BS03A.24.830',
        'TaskDescription': 'Sprint Core',
        'Customer': 'Boom Supersonic',
        'DrawingNumbers': ['BS03800107'],
        'DrawingRevisions': ['A'],
        'DrawingTitles': ['CASE, SUPPORT, FWD, INNER'],
        'DrawingQcLevels': ['2']
    }
    assert expectedChangeDetails == FTT_PDR.readChangeDetails(doc)


def test_MultiPartExampleRead():
    multiPartExample = pathlib.Path(r'test\Resources\PDR_BS03800117_122_124_0A.pdf')
    doc = pymupdf.open(multiPartExample)
    
    expectedFormatDetails = {
        'Owner': 'J. Blazas',
        'Rev': 'C',
        'DocNumber': 'CD08.3-002-01PDCR',
        'RevDate': datetime.datetime(2025, 1, 30, 0, 0)
    }

    testResult = FTT_PDR.readFormatDetails(doc)
    assert testResult == expectedFormatDetails

    expectedChangeDetails = {
        'TaskNumber': 'BS03A.24.830',
        'TaskDescription': 'Sprint Core',
        'Customer': 'BOOM SUPERSONIC',
        'DrawingNumbers': ['BS03800117', 'BS03800122', 'BS03800124'],
        'DrawingRevisions': ['A', 'A', 'A'],
        'DrawingTitles': ['NUT,SPANNER,SHAFT,AFT',      
                          'NUT,SPANNER,BEARING',
                          'NUT,SPANNER,SHAFT,FWD'],
        'DrawingQcLevels': ['2', '2', '2']
    }
    testResult = FTT_PDR.readChangeDetails(doc)
    assert expectedChangeDetails == testResult