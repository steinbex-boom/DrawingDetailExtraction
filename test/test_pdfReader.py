import pytest
import pandas as pd
import pdfReader

def test_pdfReader():
    df = pd.read_csv(r'test\Resources\drawingTestData.csv')
    for index, row in df.iterrows():
        assert pdfReader.readPDF(row['Path'])
        
