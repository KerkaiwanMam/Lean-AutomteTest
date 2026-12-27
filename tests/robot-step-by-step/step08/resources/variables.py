"""ค่าที่เปลี่ยนตามเครื่อง/สภาพแวดล้อม อ่านจาก environment variable และมีค่า default สำหรับเครื่องตัวเอง"""
import os

BASE_URL = os.getenv("BASE_URL", "http://localhost:3000")
HEADLESS = os.getenv("HEADLESS", "True").lower() != "false"
BROWSER_CHANNEL = os.getenv("BROWSER_CHANNEL", "chrome")

# บัญชีฝึกของ ShopLab (ข้อมูล seed) งานจริงให้อ่านรหัสผ่านจาก environment variable หรือ vault เท่านั้น
CUSTOMER = {"username": "customer", "password": os.getenv("CUSTOMER_PASS", "Passw0rd!")}
LOCKED = {"username": "locked", "password": os.getenv("LOCKED_PASS", "Passw0rd!")}
