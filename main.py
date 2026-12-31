from fastapi import FastAPI
import json
app=FastAPI()

#feature one : read data from the json or the database 
def read_data():
    with open("student.json","r") as file:
        return json.load(file)


@app.get("/")
def get_student():
    data=read_data()
    return data