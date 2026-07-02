from fastapi import FastAPI , HTTPException 
from pydantic import BaseModel,Field
from typing import Optional


app = FastAPI()

class CourseCreate(BaseModel):
    code :str = Field(...,min_length= 3)
    name :str = Field(...,min_length= 3)
    duration :int = Field(...,gt = 0) 
    fee : int = Field(...,ge = 0)




courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]


# python -m uvicorn main:app --reload



@app.post("/courses")
def add_courses(course_ :CourseCreate):
    for course in courses:
        if course["code"] == course_.code:
            raise HTTPException(status_code=409 , detail= "Ma da ton tai ")
        
    new_course = {
        "id" : len(courses) + 1,
        "code" : course_.code,
        "name" : course_.name,
        "duration" : course_.duration,
        "fee": course_.fee
    }
    courses.append(new_course)
    return{
        "message" : "Theem thanh cong",
        "data" : courses
    }


@app.put("/courses/{course_id}")
def update_course(course_id :int , course_data :CourseCreate):
    found = None
    
    for course in courses:
        if course['id'] == course_id :
            found = course
            break
    
    if found is None:
        raise HTTPException(status_code=404 , detail="Không tìm thấy mã")
    
    for course_l in courses:
        if course_l["code"] == course_data.code and course_l["id"] != course_id:
            raise HTTPException(status_code=409 , detail="Code này đã bị trùng")
    
    # if course_data.name.strip() == "":
    #     raise HTTPException(status_code=400 , detail= "Tên không được để trống")
    
    # if course_data.duration <= 0:
    #     raise HTTPException(status_code=400 , detail="Số phải lớn hơn 0")
    
    # if course_data.fee < 0:
    #     raise HTTPException(status_code=400 , detail="Số phải lớn hơn hoăc bằng 0")
    
    found.update(course_data.model_dump())
    return found

    


@app.delete("/course/{course_id}")
def delete_course(course_id :int):
    for course in courses:
        if course_id == course["id"]:
            courses.remove(course)
            return courses
            # raise HTTPException(status_code=204 , detail="Da xoa thanh cong")
        
    raise HTTPException(status_code=404 , detail="Khoong tim thay")



@app.get("/courses/{course_id}")
def get_course_details(course_id :int):
    for course in courses:
        if course["id"] == course_id:
            return course