from fastapi import FastAPI, HTTPException
courses = [
    {
        "id": 1,
        "code": "PY101",
        "name": "Python Basic",
        "level": "beginner",
        "price": 1500000
    },
    {
        "id": 2,
        "code": "FA101",
        "name": "FastAPI Basic",
        "level": "beginner",
        "price": 2000000
    }
]
app = FastAPI()


@app.get("/health")
def health():
    return {
        "message": "API is running"
    }


@app.get("/courses")
def courses():
    return courses


@app.get("/courses/{course_id}")
def seach_courses(course_id: int):
    flag = True
    if course_id < 0:
        raise HTTPException(
            status_code=400,
            detail='dữ liệu không hợp lệ'
        )
    for c in courses:
        if course_id == c['id']:
            flag = False
            return c

    if flag:
        raise HTTPException(
            status_code=404,
            detail='không tìm thấy danh sách'
        )
