from fastapi import FastAPI
import json
app=FastAPI()


def read_data():
    with open("student.json","r") as file:
        return json.load(file)


@app.get("/")
def get_student():
    data=read_data()
    return data