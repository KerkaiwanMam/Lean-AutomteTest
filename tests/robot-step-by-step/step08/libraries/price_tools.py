"""Keyword ที่เขียนด้วย Python: งานคำนวณ/แปลงข้อมูลที่ไม่ต้องแตะ browser จึงทดสอบแยกได้ง่าย"""
import re

from robot.api.deco import keyword


@keyword("Parse Price")
def parse_price(text):
    """แปลงข้อความราคา เช่น ``฿1,016.50`` เป็นตัวเลข ``1016.5``"""
    cleaned = re.sub(r"[^\d.]", "", text)
    if not cleaned:
        raise ValueError(f"อ่านราคาจาก '{text}' ไม่ได้")
    return float(cleaned)


@keyword("Prices Should Be In Ascending Order")
def prices_should_be_in_ascending_order(prices):
    """fail พร้อมบอกตำแหน่งแรกที่เรียงผิด"""
    for i in range(1, len(prices)):
        if prices[i] < prices[i - 1]:
            raise AssertionError(f"ราคาลำดับที่ {i + 1} ({prices[i]}) น้อยกว่าลำดับที่ {i} ({prices[i - 1]})")
