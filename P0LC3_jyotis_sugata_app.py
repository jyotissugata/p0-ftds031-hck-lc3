from fastapi import FastAPI
import pandas as pd

app = FastAPI()
password = 'secret123'

@app.get("/")
def getMain():
    df = pd.read_csv('P0LC3_jyotis_sugata_data_clean.csv')

    return{
        "message" : "This is detail page",
        "dataDict" : df.to_dict(),
        "dataRecords" : df.to_dict(orient='records')
    } 
