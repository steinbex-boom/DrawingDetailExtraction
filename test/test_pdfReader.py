import pytest
import pandas as pd
import pathlib
import pdfReader

@pytest.fixture
def testData():
    df = pd.read_csv(r'test\Resources\drawingTestData.csv')
    return df


def test_scrapeRev(testData):
    for index, row in testData.iterrows():
        assert row['Revision'] == pdfReader.scrapeRev(row['Path'])
        
def test_scrapePartNumber(testData):
    for index, row in testData.iterrows():
        assert row['Part Number'] == pdfReader.scrapePartNumber(pathlib.Path('test') / row['Path'])
