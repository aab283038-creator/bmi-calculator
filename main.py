from fastapi import FastAPI, Query
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse # تم إضافة هذا السطر لقراءة ملف الـ HTML
from enum import Enum
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# تعديل المسار الرئيسي ليعرض صفحة cala.html بدلاً من رسالة الجيسون القديمة
@app.get("/", response_class=HTMLResponse)
async def root():
    # كود يقرأ ملف cala.html ويرسله للمتصفح مباشرة
    if os.path.exists("cala.html"):
        with open("cala.html", "r", encoding="utf-8") as f:
            return f.read()
    return "<h3>ملف cala.html غير موجود بجانب ملف main.py</h3>"

@app.post("/", description="this is Post end point")
async def post():
    return {"message": "from post"}

@app.put("/", deprecated=True)
async def put():
    return {"message": "from put endpoint"}

@app.get("/users")
async def users_list():
    return {"message": "this is users path parameters"}

@app.get("/users/1")
async def admin_user():
    return {"message": "hello this is admain page"}

@app.get("/users/{user_id}")
async def get_user(user_id: int):
    return {"user id": user_id}

class ListUser(str, Enum):
    admin = "1" # تم تعديل القيم لنصوص لتجنب مشاكل الـ Enum مع الـ الروابط
    manager = "2"
    user = "3"

@app.get("/{user_type}/{user_id}")
async def get_user_type(user_type: ListUser, user_id: int):
    return {"this is": [user_type.name, user_id]}

@app.get("/calculate_bmi")
async def calculate_bmi(weight: float, height: float):
    # حساب مؤشر كتلة الجسم: الوزن تقسيم (الطول بالمتر مربع)
    bmi = weight / (height ** 2)
    
    # تحديد التصنيف بناءً على النتيجة
    if bmi < 18.5:
        category = "نقص في الوزن"
    elif 18.5 <= bmi < 24.9:
        category = "وزن طبيعي"
    elif 25 <= bmi < 29.9:
        category = "زيادة في الوزن"
    else:
        category = "سمنة"
        
    return {
        "bmi": round(bmi, 2),
        "category": category
    }