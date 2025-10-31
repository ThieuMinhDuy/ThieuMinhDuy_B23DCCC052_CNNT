def first_fit(blocks, size):
    for i in range(len(blocks)):
        if blocks[i] >= size:
            allocated = blocks[i]
            blocks[i] -= size
            return i, allocated
    return None, None

def best_fit(blocks, size):
    best_index = None
    best_value = float('inf')
    for i in range(len(blocks)):
        if blocks[i] >= size and blocks[i] < best_value:
            best_value = blocks[i]
            best_index = i
    if best_index is not None:
        allocated = blocks[best_index]
        blocks[best_index] -= size
        return best_index, allocated
    return None, None

def worst_fit(blocks, size):
    worst_index = None
    worst_value = -1
    for i in range(len(blocks)):
        if blocks[i] >= size and blocks[i] > worst_value:
            worst_value = blocks[i]
            worst_index = i
    if worst_index is not None:
        allocated = blocks[worst_index]
        blocks[worst_index] -= size
        return worst_index, allocated
    return None, None

# Danh sách vùng nhớ trống ban đầu
blocks = [3, 8, 7, 10]

print("Danh sách vùng nhớ trống ban đầu:", blocks)
size = int(input("Nhập kích thước tiến trình cần cấp phát (MB): "))

# First Fit
ff_blocks = blocks.copy()
idx, alloc = first_fit(ff_blocks, size)
if idx is not None:
    print(f"\n[First Fit] Cấp phát vùng {alloc}MB (vị trí {idx+1})")
    print("Vùng nhớ còn lại:", ff_blocks)
else:
    print("\n[First Fit] Không có vùng nhớ phù hợp!")

# Best Fit
bf_blocks = blocks.copy()
idx, alloc = best_fit(bf_blocks, size)
if idx is not None:
    print(f"\n[Best Fit] Cấp phát vùng {alloc}MB (vị trí {idx+1})")
    print("Vùng nhớ còn lại:", bf_blocks)
else:
    print("\n[Best Fit] Không có vùng nhớ phù hợp!")

# Worst Fit
wf_blocks = blocks.copy()
idx, alloc = worst_fit(wf_blocks, size)
if idx is not None:
    print(f"\n[Worst Fit] Cấp phát vùng {alloc}MB (vị trí {idx+1})")
    print("Vùng nhớ còn lại:", wf_blocks)
else:
    print("\n[Worst Fit] Không có vùng nhớ phù hợp!")
