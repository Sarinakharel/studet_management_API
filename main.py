from fastapi import FastAPI,HTTPException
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


#feature two : get student details by their student_id 

@app.get("/student/{student_id}")
def get_student_by_id(student_id:str):
    data=read_data()
    if student_id not in data:
       raise HTTPException(status_code=404,detail=f"studnet with the student id {student_id} not found ")

    
    return data[student_id]


#feature three: filter student by their name 
@app.get("/student")
def fetch_student_by_name(name:str):
    data=read_data()
    filtered_data={}

    for student_id,info in data.items():
        if info["name"].lower()==name.lower():
            filtered_data[student_id]=info

    if not filtered_data:
        raise HTTPException(status_code=404,detail=f"student with the name {name} not found")

    return filtered_data