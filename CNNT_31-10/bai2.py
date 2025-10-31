PAGE_SIZE = 1024  

PAGE_TABLE = {0: 3,1: 7,2: 1,3: 5}

def get_page_offset(logical_addr):
    """Tính số hiệu trang và độ lệch"""
    page_num = logical_addr // PAGE_SIZE
    offset = logical_addr % PAGE_SIZE
    return page_num, offset

def translate_address(page_num, offset):
    """Tra bảng trang để tìm địa chỉ vật lý"""
    if page_num in PAGE_TABLE:
        frame_num = PAGE_TABLE[page_num]
        physical_addr = frame_num * PAGE_SIZE + offset
        return frame_num, physical_addr
    else:
        return None, None 

def main():
    """Hàm chính"""
    logical_addr = int(input("Nhập địa chỉ logic (byte): "))

    page_num, offset = get_page_offset(logical_addr)
    print(f"\nSố hiệu trang: {page_num}")
    print(f"Độ lệch trong trang: {offset}")

    frame_num, physical_addr = translate_address(page_num, offset)
    if frame_num is not None:
        print(f"Trang {page_num} nằm ở khung {frame_num}")
        print(f"Địa chỉ vật lý: {physical_addr}")
    else:
        print("Page Fault: Trang không tồn tại trong bảng trang!")

if __name__ == "__main__":
    main()
