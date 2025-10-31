PAGE_REFERENCE_STRING = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3]
NUM_FRAMES = 3

# Mô phỏng thuật toán FIFO

def simulate_fifo(references, frames):

    frame_list = []
    page_faults = 0
    
    for page in references:
        is_fault = False
        
        if page not in frame_list:
            page_faults += 1
            is_fault = True
            
            if len(frame_list) < frames:
                frame_list.append(page)
            else:
                removed_page = frame_list.pop(0) 
                frame_list.append(page)
                print(f"  Truy cập {page}: Lỗi (Thay thế {removed_page}) -> {frame_list}")
                continue

        if is_fault and len(frame_list) <= frames:
             print(f"  Truy cập {page}: Lỗi (Nạp vào) -> {frame_list}")
        elif not is_fault:
            print(f"  Truy cập {page}: Trúng (Hit) -> {frame_list}")
            
    return page_faults

#    Mô phỏng thuật toán LRU
def simulate_lru(references, frames):

    frame_list = []
    page_faults = 0

    for page in references:
        is_fault = False
        
        if page in frame_list:
            frame_list.remove(page)
            frame_list.append(page)
            print(f"  Truy cập {page}: Trúng (Hit) -> {frame_list}")
            
        else:
            page_faults += 1
            is_fault = True
            
            if len(frame_list) < frames:
                frame_list.append(page)
                print(f"  Truy cập {page}: Lỗi (Nạp vào) -> {frame_list}")
            else:
                removed_page = frame_list.pop(0) 
                frame_list.append(page)
                print(f"  Truy cập {page}: Lỗi (Thay thế {removed_page}) -> {frame_list}")
            
    return page_faults

if __name__ == "__main__":
    print(f"Dãy truy cập: {PAGE_REFERENCE_STRING}")
    print(f"Số lượng Khung: {NUM_FRAMES}")

    faults_fifo = simulate_fifo(PAGE_REFERENCE_STRING, NUM_FRAMES)
    print(f"\nKết quả FIFO: Tổng số lỗi trang = {faults_fifo}")

    faults_lru = simulate_lru(PAGE_REFERENCE_STRING, NUM_FRAMES)
    print(f"\nKết quả LRU: Tổng số lỗi trang = {faults_lru}")
