'''
PHẦN 1: PHÂN TÍCH INPUT/OUTPUT

Input:
- Danh sách books (list các dict)
- Mỗi book có thể có:
  + id
  + title
  + quantity (có thể thiếu hoặc sai dữ liệu)

Output:
- Danh sách sách sắp hết hàng (quantity <= 5)
- Hoặc message nếu không có sách nào phù hợp

Điều kiện xác định sách sắp hết hàng:
- Có trường quantity
- quantity >= 0
- quantity <= 5


PHẦN 2: ĐỀ XUẤT GIẢI PHÁP

Giải pháp 1: Dùng vòng lặp for
- Duyệt từng sách
- Kiểm tra điều kiện thủ công
- Append vào list kết quả

Giải pháp 2: Dùng list comprehension
- Lọc trực tiếp trong 1 dòng
- Kết hợp điều kiện lọc


PHẦN 3: SO SÁNH

Tiêu chí              | for loop        | list comprehension
---------------------|-----------------|-------------------
Độ dễ hiểu           | Cao             | Trung bình
Độ ngắn gọn          | Thấp            | Cao
Dễ xử lý bẫy dữ liệu | Cao             | Trung bình
Dễ bảo trì           | Cao             | Trung bình

Lựa chọn:
- Chọn for loop

Lý do:
- Dễ kiểm soát điều kiện lọc
- Dễ xử lý trường hợp thiếu quantity và quantity âm
- Phù hợp bài học nhập môn


PHẦN 4: THIẾT KẾ LUỒNG XỬ LÝ

- Khởi tạo FastAPI
- Khai báo danh sách books
- Tạo endpoint GET /books/low-stock
- Khởi tạo list kết quả rỗng
- Duyệt từng book trong books:
    + Nếu thiếu quantity → bỏ qua
    + Nếu quantity < 0 → bỏ qua
    + Nếu quantity <= 5 → thêm vào kết quả
- Nếu kết quả rỗng:
    + trả message: không có sách sắp hết hàng
- Ngược lại:
    + trả danh sách sách sắp hết hàng
'''

from fastapi import FastAPI

app = FastAPI()

books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design", "quantity": 20}
]

@app.get("/books")
def get_books():
    low_stock = [book for book in books if "quantity" in book and book["quantity"] >= 0 
                 and book["quantity"] <= 5]

    if not low_stock:
        return {
            "message": "Không có sách nào sắp hết hàng",
            "data": []
        }
    return {
        "message": "Danh sách sản phẩm sắp hết hàng",
        "data": low_stock
    }
    