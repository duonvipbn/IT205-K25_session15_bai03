import sys

MAX_CAPACITY = 50
BASE_PRICE = 2000.0

available_seats = 50
flight_revenue = 0.0

def calculate_ticket_cost(quantity: int, ticket_class: int) -> float:
    if ticket_class == 1:
        class_price = BASE_PRICE
        class_name = "Economy"
    else:
        class_price = BASE_PRICE * 1.5
        class_name = "Business"
        
    subtotal = class_price * quantity
    service_fee = subtotal * 0.05
    total_payment = subtotal + service_fee
    
    print("\n-> Xác nhận đặt chỗ:")
    print(f"Số lượng: {quantity} | Hạng: {class_name}")
    print(f"Tạm tính: ${subtotal:.1f}")
    print(f"Phí dịch vụ (5%): ${service_fee:.1f}")
    print(f"Tổng thanh toán: ${total_payment:.1f}")
    
    return total_payment

def process_booking(quantity: int, total_payment: float) -> bool:
    global available_seats, flight_revenue
    if quantity > available_seats:
        print(f"Giao dịch thất bại: Rất tiếc, chuyến bay chỉ còn [{available_seats}] chỗ trống.")
        return False
    available_seats -= quantity
    flight_revenue += total_payment
    print(f"Đặt vé thành công! Ghế trống còn lại: {available_seats}")
    return True

def process_refund(quantity: int) -> float:
    global available_seats, flight_revenue
    if available_seats + quantity > MAX_CAPACITY:
        print("Lỗi: Số lượng vé hủy vượt quá số vé đã bán ra.")
        return -1.0
    refund_per_ticket = BASE_PRICE * 0.8
    total_refund = refund_per_ticket * quantity
    available_seats += quantity
    flight_revenue -= total_refund
    return total_refund

def display_flight_status():
    booked_seats = MAX_CAPACITY - available_seats
    print("\n--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---")
    print(f"Sức chứa tối đa: {MAX_CAPACITY}")
    print(f"Ghế đã đặt: {booked_seats}")
    print(f"Ghế trống: {available_seats}")
    print(f"Tổng doanh thu hiện tại: ${flight_revenue:.1f}")

def main():
    while True:
        print("\n============= SKYBOOKING SYSTEM =============")
        print("Chuyến bay: VN2026 | Khởi hành: Hà Nội")
        print("1. Đặt vé máy bay")
        print("2. Hủy vé & Hoàn tiền")
        print("3. Xem tình trạng chuyến bay")
        print("4. Đóng hệ thống")
        print("=============================================")
        
        choice = input("Chọn chức năng (1-4): ").strip()
        
        if choice == "1":
            print("\n--- ĐẶT VÉ MÁY BAY ---")
            try:
                quantity = int(input("Nhập số lượng vé: "))
                if quantity <= 0:
                    print("Lỗi: Số lượng vé phải lớn hơn 0.")
                    continue
                    
                ticket_class = int(input("Chọn hạng vé (1: Economy, 2: Business): "))
                if ticket_class not in [1, 2]:
                    print("Lỗi: Hạng vé không hợp lệ (Chỉ chọn 1 hoặc 2).")
                    continue
                
                total_cost = calculate_ticket_cost(quantity, ticket_class)
                process_booking(quantity, total_cost)
            except ValueError:
                print("Lỗi: Vui lòng nhập dữ liệu số nguyên hợp lệ.")
                
        elif choice == "2":
            print("\n--- HỦY VÉ & HOÀN TIỀN ---")
            try:
                quantity = int(input("Nhập số lượng vé muốn hủy: "))
                if quantity <= 0:
                    print("Lỗi: Số lượng vé hủy phải lớn hơn 0.")
                    continue
                    
                refund_amount = process_refund(quantity)
                if refund_amount != -1.0:
                    print(f"Hủy vé thành công. Hệ thống đã hoàn lại: ${refund_amount:.1f} (80% giá cơ bản).")
                    print(f"Ghế trống hiện tại: {available_seats}")
            except ValueError:
                print("Lỗi: Vui lòng nhập dữ liệu số nguyên hợp lệ.")
                
        elif choice == "3":
            display_flight_status()
            
        elif choice == "4":
            print("\nCảm ơn quý khách đã sử dụng dịch vụ của SkyBooking!")
            sys.exit()
            
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 4.")

if __name__ == "__main__":
    main()