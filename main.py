from fastapi import FastAPI
import pandas as pd

app = FastAPI()

#end point --> pintu yang akan nge handle req dengan spek berikut
# HTTP fuctionc: GET
# URL : / (halaman utama/ main page)

@app.get("/")
def handleGetAll():
    # doing process..

    return {"msg":"Hello world"}

# end point 2 --> handle req data dari csv 
# fuction --> get 
# url --> data 

#loading data 
@app.get("/data")
def handleGetData():
    df = pd.read_csv("bikeshare_trips.csv")
    df = df.dropna()
    return {
    "data": df.to_dict(orient="records")
    }

@app.get("/data/{trip_id}")
def handleGetTrip(trip_id: int):
    df = pd.read_csv("bikeshare_trip.csv")
    df = df.dropna()

    df.query(f"trip_id == {trip_id}")

    return { 
        "data" : df.to_dict(orient="records")
    }