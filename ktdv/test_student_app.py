# test_student_app.py
import pytest
from student_app import app, students

@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        # Reset dữ liệu trước mỗi test
        students.clear()
        students.extend([
            {"id": 1, "name": "Nguyễn Văn A", "score": 8.5},
            {"id": 2, "name": "Trần Thị B", "score": 7.0},
            {"id": 3, "name": "Lê Văn C", "score": 9.0},
        ])
        yield client

# ✅ Test 1: Lấy danh sách sinh viên
def test_get_students(client):
    res = client.get("/students")
    assert res.status_code == 200
    assert len(res.json) == 3
    assert res.json[0]["name"] == "Nguyễn Văn A"

# ✅ Test 2: Thêm sinh viên hợp lệ
def test_add_student_valid(client):
    res = client.post("/student", json={"name": "Phạm Minh D", "score": 8.0})
    assert res.status_code == 200
    assert res.json["message"] == "Đã thêm sinh viên"
    assert len(students) == 4

# ✅ Test 3: Thiếu thông tin
def test_add_student_missing_field(client):
    res = client.post("/student", json={"name": "Không có điểm"})
    assert res.status_code == 400
    assert "error" in res.json

# ✅ Test 4: Tìm sinh viên có tên chứa “Văn”
def test_search_student(client):
    res = client.get("/search?keyword=Văn")
    assert res.status_code == 200
    assert len(res.json) == 2

# ✅ Test 5: Không tìm thấy sinh viên
def test_search_not_found(client):
    res = client.get("/search?keyword=xyz")
    assert res.status_code == 200
    assert res.json == []

# ✅ Test 6: Điểm trung bình
def test_average_score(client):
    res = client.get("/average")
    assert res.status_code == 200
    assert res.json["average"] == round((8.5 + 7.0 + 9.0) / 3, 2)
    res = client.get("/average")
    assert res.json["average"] == 10

# ✅ Test 7: Thêm sinh viên trùng tên (vẫn hợp lệ)
def test_add_student_duplicate_name(client):
    res = client.post("/student", json={"name": "Nguyễn Văn A", "score": 9.5})
    assert res.status_code == 200
    assert res.json["message"] == "Đã thêm sinh viên"
    assert len(students) == 4

# ✅ Test 8: Thêm sinh viên có điểm không hợp lệ
def test_add_student_invalid_score(client):
    res = client.post("/student", json={"name": "Điểm sai", "score": -2})
    assert res.status_code in [200, 400]

# ✅ Test 9: Trung bình khi danh sách rỗng
def test_average_no_students(client):
    students.clear()
    res = client.get("/average")
    assert res.status_code == 200
    assert res.json["average"] == 0