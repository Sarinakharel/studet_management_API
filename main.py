from fastapi import FastAPI,HTTPException, Query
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

#feature four :filter student by their course 
@app.get("/stud")
def get_student_by_course(course:str):
    data=read_data()
    filtered_students_by_course={}

    for student_id,info in data.items():
        if info["course"].lower()==course.lower():
            filtered_students_by_course[student_id]=info

    if not filtered_students_by_course:
        raise HTTPException(status_code=404,detail=f"student with the course {course} not found")

    return filtered_students_by_course

#feature five:sort student by their name ,age 
SORT_FIELDS=["name",'age']
SORT_ORDER=["asc","desc"]

@app.get("/students/sort")
def sort_students(sort_by:str,order:str):
    if sort_by not in SORT_FIELDS:
        raise HTTPException(status_code=400,detail=f"invalid sort field {sort_by}.valid fields are {SORT_FIELDS}")

    if order not in SORT_ORDER:
        raise HTTPException(status_code=400,detail=f"invalid sort order{order}.valid orders are {SORT_ORDER}")

    data=read_data()
    student=[]
    for student_id,info in data.items():
        info["id"]=student_id
        student.append(info)

    reverse=(order=="desc")
    sort_student=sorted(student,key=lambda x:x[sort_by],reverse=reverse)
    return sort_student


#feature six :fetching data pagewise 
@app.get("/paginate")
def paginate_student(page:int=Query(1,ge=1,description="The page number you want to view")
                     ,limit:int=Query(2,ge=1, le=100 ,description="The number of students to display per page")):
    data=read_data()

    #step1:turn the dictionary into a list and putting the student id into the list 

    student_list=[]
    for student_id ,info in data.items():
        info["id"]=student_id
        student_list.append(info)

    start=(page-1)*limit
    end=start+limit
    page_student=student_list[start:end]
    total_student=len(student_list)

    return{
        "page":page,
        "limit":limit,
        "total_student":total_student,
        "students":page_student
    }