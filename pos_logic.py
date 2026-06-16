import logging

# Cấu hình logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# Dữ liệu thực đơn
DRINK_MENU = {
    "P1": {"name": "Phin Sữa Đá", "price": 35000},
    "F1": {"name": "Freeze Trà Xanh", "price": 55000},
    "T1": {"name": "Trà Sen Vàng", "price": 45000}
}

# Custom Exceptions
class ItemNotFoundError(Exception):
    pass

class InvalidQuantityError(Exception):
    pass

def calculate_total(order):
    """Tính tổng tiền từ danh sách đơn hàng."""
    total = 0
    for item in order:
        total += item['price'] * item['quantity']
    return total

def add_to_order(drink_code, quantity_str, order):
    """Thêm món vào giỏ, kiểm tra các điều kiện đầu vào."""
    code = drink_code.upper().strip()
    
    # Kiểm tra mã đồ uống
    if code not in DRINK_MENU:
        logging.warning(f"ItemNotFoundError - Code: {code}")
        raise ItemNotFoundError("Mã đồ uống không hợp lệ, vui lòng kiểm tra lại thực đơn!")
    
    # Kiểm tra số lượng
    try:
        quantity = int(quantity_str)
    except ValueError:
        logging.error("ValueError - Invalid quantity input")
        raise ValueError("Vui lòng nhập số lượng là một số nguyên!")
        
    if quantity <= 0:
        logging.warning(f"InvalidQuantityError - Quantity: {quantity}")
        raise InvalidQuantityError("Số lượng phải lớn hơn 0!")
        
    # Thêm vào giỏ
    item = {
        "code": code,
        "name": DRINK_MENU[code]["name"],
        "price": DRINK_MENU[code]["price"],
        "quantity": quantity
    }
    order.append(item)
    logging.info(f"Added {quantity} of {code} to order")