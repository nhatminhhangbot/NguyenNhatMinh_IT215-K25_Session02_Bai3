"""
1. Input: Danh sách thô chứa thông tin của tất cả sinh viên trong hệ thống (id, name, status).
2. Output: Một object JSON chứa thông báo (message) và danh sách (data) chỉ gồm các sinh viên có trạng thái đang học.
3. Điều kiện xác định sinh viên đang học: Sinh viên có trường dữ liệu status == "active".
4. Các bước xử lý API GET /students/active:
    + Tiếp nhận yêu cầu: API nhận request GET từ phía client gửi tới endpoint /students/active.
    + Lọc dữ liệu: Duyệt qua danh sách sinh viên ban đầu và lọc ra các sinh viên thỏa mãn điều kiện status == "active".
    + Kiểm tra điều kiện: 
        + Nếu không có sinh viên "active", trả về thông báo "Không có sinh viên đang học" và danh sách (data) rỗng. 
        + Nếu có, trả về thông báo "Danh sách sinh viên đang học" và danh sách (data) các sinh viên "active".
    + Phản hồi: Trả về dữ liệu dưới dạng JSON với mã trạng thái HTTP 200 (OK).
"""

from fastapi import FastAPI
app = FastAPI()

students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]


@app.get("/students/active")
def get_active_students():
    active_students = [
        student for student in students if student["status"] == "active"]
    if not active_students:
        return {
            "message": "Không có sinh viên đang học",
            "data": []
        }
    return {
        "message": "Danh sách sinh viên đang học",
        "data": active_students
    }
