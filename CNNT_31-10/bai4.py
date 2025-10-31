import random

free_blocks = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
files = {} 

def create_linked(filename, n_blocks):
    """Phân phối theo phương pháp liên kết"""
    global free_blocks, files
    if n_blocks > len(free_blocks):
        print("❌ Không đủ block trống!")
        return
    allocated = random.sample(free_blocks, n_blocks)
    allocated.sort()
    for b in allocated:
        free_blocks.remove(b)

    linked = {allocated[i]: allocated[i+1] if i+1 < n_blocks else None for i in range(n_blocks)}
    files[filename] = ("linked", linked)
    print(f"✅ File '{filename}' được tạo bằng Linked Allocation với các block: {allocated}")

def create_indexed(filename, n_blocks):
    """Phân phối theo phương pháp chỉ mục"""
    global free_blocks, files
    if n_blocks + 1 > len(free_blocks):  
        print("❌ Không đủ block trống!")
        return

    index_block = random.choice(free_blocks)
    free_blocks.remove(index_block)

    data_blocks = random.sample(free_blocks, n_blocks)
    for b in data_blocks:
        free_blocks.remove(b)

    files[filename] = ("indexed", {"index": index_block, "data": data_blocks})
    print(f"✅ File '{filename}' được tạo bằng Indexed Allocation.")
    print(f"   Block chỉ mục: {index_block}, chứa danh sách {data_blocks}")

def read_file(filename):
    """Hiển thị các block được sử dụng của file"""
    if filename not in files:
        print("❌ File không tồn tại!")
        return
    method, info = files[filename]
    print(f"\n📘 Đọc file '{filename}' ({method.upper()} Allocation):")
    if method == "linked":
        print("Chuỗi liên kết:", end=" ")
        start = list(info.keys())[0]
        while start is not None:
            print(start, end=" -> ")
            start = info[start]
        print("NULL")
    elif method == "indexed":
        print(f"Block chỉ mục: {info['index']}")
        print(f"Danh sách block dữ liệu: {info['data']}")

def delete_file(filename):
    """Xóa file và trả block lại danh sách trống"""
    global free_blocks
    if filename not in files:
        print("❌ File không tồn tại!")
        return
    method, info = files.pop(filename)
    if method == "linked":
        freed = list(info.keys())
    else:  
        freed = [info["index"]] + info["data"]
    free_blocks += freed
    free_blocks.sort()
    print(f"🗑️ File '{filename}' đã bị xóa. Các block {freed} được trả lại.")

def main():
    while True:
        print("\n===== MENU =====")
        print("1. Tạo file (Linked Allocation)")
        print("2. Tạo file (Indexed Allocation)")
        print("3. Đọc file")
        print("4. Xóa file")
        print("5. Xem danh sách block trống")
        print("0. Thoát")
        choice = input("Chọn chức năng: ")

        if choice == "1":
            name = input("Nhập tên file: ")
            n = int(input("Nhập số block cần cấp phát: "))
            create_linked(name, n)
        elif choice == "2":
            name = input("Nhập tên file: ")
            n = int(input("Nhập số block cần cấp phát: "))
            create_indexed(name, n)
        elif choice == "3":
            name = input("Nhập tên file cần đọc: ")
            read_file(name)
        elif choice == "4":
            name = input("Nhập tên file cần xóa: ")
            delete_file(name)
        elif choice == "5":
            print("📂 Các block trống hiện tại:", free_blocks)
        elif choice == "0":
            print("Kết thúc chương trình.")
            break
        else:
            print("❌ Lựa chọn không hợp lệ!")

if __name__ == "__main__":
    main()
