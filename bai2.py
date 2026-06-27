# PHÂN TÍCH LỖI
# câu 1: Endpoint hiện tại là /student
# câu 2: Gọi /students bị 404 vì route này chưa được khai báo
# câu 3: /student mang nghĩa một sinh viên, không phù hợp yêu cầu lấy danh sách
# câu 4: return students[0] chỉ trả về sinh viên đầu tiên
# câu 5: API đúng theo yêu cầu khách hàng là GET /students

# SỬA LỖI
from fastapi import FastAPI
app = FastAPI()
students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]
@app.get("/students")
def get_students():
    return students