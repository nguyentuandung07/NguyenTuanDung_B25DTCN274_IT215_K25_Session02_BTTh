from fastapi import FastAPI, HTTPException, Path

# Khởi tạo ứng dụng FastAPI
app = FastAPI(
    title="Course Management API",
    description="Mini API quản lý danh sách khóa học",
    version="1.0.0"
)

# Dữ liệu mẫu (mock data) với 3 khóa học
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
    },
    {
        "id": 3,
        "code": "JS202",
        "name": "Advanced JavaScript",
        "level": "advanced",
        "price": 2500000
    }
]

# API 1: Kiểm tra hệ thống
@app.get("/health", tags=["System"])
def check_health():
    return {"message": "API is running"}

# API 2: Lấy danh sách khóa học
@app.get("/courses", tags=["Courses"])
def get_all_courses():
    return courses

# API 3: Xem chi tiết khóa học
@app.get("/courses/{course_id}", tags=["Courses"])
def get_course_detail(
    course_id: int = Path(..., title="ID của khóa học", gt=0, description="ID phải là số nguyên lớn hơn 0")
):
    """
    Lấy thông tin chi tiết của một khóa học dựa trên ID.
    - Trả về chi tiết khóa học nếu tìm thấy.
    - Trả về lỗi 404 nếu không tìm thấy.
    - FastAPI tự động trả về lỗi 422 (Unprocessable Entity) nếu course_id <= 0 nhờ tham số `gt=0` trong `Path`.
    """
    # Tìm kiếm khóa học trong danh sách
    for course in courses:
        if course["id"] == course_id:
            return course
            
    # Nếu vòng lặp kết thúc mà không tìm thấy, trả về lỗi 404
    raise HTTPException(status_code=404, detail="Không tìm thấy khóa học")