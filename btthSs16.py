blood_inventory = [
    "BL001-Nguyen Van A-O+-250-31/12/2026",
    "BL002-Tran Thi B-A--350-15/11/2026",
    "BL003-Le Van C-AB+-250-20/10/2026"
]


def find_blood_bag(inventory, bag_id):

    # Chuẩn hóa mã tìm kiếm
    search_target = bag_id.strip().upper() + "-"
    for index in range(len(inventory)):
        if inventory[index].upper().startswith(search_target):
            return index
    return -1


def display_inventory(inventory):
    if len(inventory) == 0:
        print("\nKho máu hiện chưa có túi máu nào.")
        return

    print("\n--- DANH SÁCH KHO MÁU ---")
    print(f"{'Mã Túi':<6} | {'Người Hiến':<16} | {'Nhóm Máu':<8} | {'Thể Tích':<8} | {'Ngày Hết Hạn'}")
    print("-" * 62)
    
    total_volume = 0
    for bag in inventory:
        # Bóc tách chuỗi thành list con để xử lý
        parts = bag.split("-")
        bag_id = parts[0]
        donor_name = parts[1]
        blood_type = parts[2]
        volume = int(parts[3])
        expiry_date = parts[4]
        
        # Cộng dồn thể tích
        total_volume += volume
        
        # In căn lề với f-string
        print(f"{bag_id:<6} | {donor_name:<16} | {blood_type:<8} | {str(volume) + ' ml':<8} | {expiry_date}")
        
    print("-" * 62)
    print(f"Tổng thể tích máu trong kho: {total_volume} ml.")


def add_blood_bag(inventory):
    print("\n--- NHẬP TÚI MÁU MỚI ---")
    
    # Xử lý Mã túi máu
    raw_id = input("Nhập mã túi máu mới: ").strip()
    if len(raw_id) == 0:
        print("\nLỗi: Mã túi máu không được để trống!")
        return
        
    bag_id = raw_id.upper()
    if find_blood_bag(inventory, bag_id) != -1:
        print(f"\nLỗi: Mã túi máu {bag_id} đã tồn tại! Vui lòng nhập mã khác.")
        return

    # Xử lý Tên người hiến
    raw_name = input("Nhập tên người hiến: ").strip()
    if len(raw_name) == 0:
        print("\nLỗi: Tên người hiến không được để trống!")
        return
    donor_name = raw_name.title()

    # Xử lý Nhóm máu
    blood_type = input("Nhập nhóm máu: ").strip().upper()

    # Xử lý Thể tích
    raw_vol = input("Nhập thể tích (ml): ").strip()
    if not raw_vol.isdigit() or int(raw_vol) <= 0:
        print("\nLỗi: Thể tích phải là số nguyên lớn hơn 0!")
        return
    volume = raw_vol

    # Xử lý Ngày hết hạn
    expiry_date = input("Nhập ngày hết hạn (DD/MM/YYYY): ").strip()

    # Chuẩn hóa và nối lại thành 1 chuỗi
    new_bag = "-".join([bag_id, donor_name, blood_type, volume, expiry_date])
    inventory.append(new_bag)
    
    print(f"\nThành công: Đã nhập túi máu {bag_id} vào kho!")
    print("\nSau khi chuẩn hóa, dữ liệu được lưu vào list là:")
    print(new_bag)


def update_expiry(inventory):
    print("\n--- GIA HẠN / SỬA NGÀY HẾT HẠN ---")
    raw_id = input("Nhập mã túi máu cần cập nhật: ").strip()
    
    if len(raw_id) == 0:
        print("\nLỗi: Mã túi máu không được để trống!")
        return
        
    bag_id = raw_id.upper()
    index = find_blood_bag(inventory, bag_id)
    
    if index == -1:
        print(f"\nLỗi: Không tìm thấy túi máu {bag_id} trong kho!")
        return

    new_expiry = input("Nhập ngày hết hạn mới: ").strip()
    
    # Lấy chuỗi hiện tại, tách ra thành mảng, sửa phần tử cuối và ghép lại
    bag_details = inventory[index].split("-")
    bag_details[4] = new_expiry
    
    # Gán đè chuỗi mới vào vị trí cũ
    inventory[index] = "-".join(bag_details)
    
    print(f"\nThành công: Đã cập nhật ngày hết hạn cho túi máu {bag_id}!")


def remove_blood_bag(inventory):
    print("\n--- XUẤT / HỦY TÚI MÁU ---")
    raw_id = input("Nhập mã túi máu cần xuất/hủy: ").strip()
    
    if len(raw_id) == 0:
        print("\nLỗi: Mã túi máu không được để trống!")
        return
        
    bag_id = raw_id.upper()
    index = find_blood_bag(inventory, bag_id)
    
    if index == -1:
        print(f"\nLỗi: Không tìm thấy túi máu {bag_id} trong kho!")
        return
        
    # Xóa khỏi danh sách bằng pop()
    inventory.pop(index)
    print(f"\nThành công: Đã xuất túi máu {bag_id} khỏi kho!")



def main():
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===")
        print("1. Xem danh sách túi máu trong kho")
        print("2. Nhập túi máu mới")
        print("3. Gia hạn / Sửa ngày hết hạn")
        print("4. Xuất / Hủy túi máu")
        print("5. Thoát chương trình")
        print("========================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        match choice:
            case "1":
                display_inventory(blood_inventory)
            case "2":
                add_blood_bag(blood_inventory)
            case "3":
                update_expiry(blood_inventory)
            case "4":
                remove_blood_bag(blood_inventory)
            case "5":
                print("\nCảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!")
                break
            case _:
                print("\nLựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")

main()