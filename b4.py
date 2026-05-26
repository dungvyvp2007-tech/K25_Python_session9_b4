order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]
while True:
    print('\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====')
    print('1. Hiển thị danh sách đơn hàng')
    print('2. Cập nhật danh sách đơn hàng')
    print('3. Thống kê đơn hàng theo trạng thái')
    print('4. Thoát chương trình')

    choice = input('Nhập lựa chọn của bạn: ')
    print()
    if choice not in ["1","2","3","4"] :
        print('Vui lòng nhập từ 1-4!')
    elif choice == "1":
        if order_list == "":
            print('Danh sách đơn hàng hiện đang trống.')
        else:
            print('Danh sách đơn hàng hiện tại: ')
            for id, status in enumerate(order_list,start=1):
                print(f'{id} - {status}')
    elif choice == "2":
        while True:
            print('----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----')
            print('1. Thêm đơn hàng mới')
            print('2. Sửa đơn hàng theo vị trí')
            print('3. Xóa đơn hàng theo vị trí')
            print('4. Quay lại menu chính')

            choose = input('Nhập lựa chọn của bạn: ')
            print()
            if choose not in ["1","2","3","4"] :
                print('Vui lòng nhập từ 1-4!')
            elif choose == "1":
                new_order_id = input('Nhập mã đơn hàng mới: ').strip().upper()
                while True:
                    new_order_status = input('Nhập trạng thái (PENDING|DELIVERING|COMPLETED|CANCELLED): ').strip().upper()
                    if new_order_status not in ["PENDING","DELIVERING","COMPLETED","CANCELLED"] :
                        print('Trạng thái không hợp lệ. Vui lòng nhập lại')
                        continue
                    break
                new_order = f'{new_order_id} - {new_order_status}'
                order_list.append(new_order)
                print('Thêm đơn hàng thành công!')
            elif choose == "2":
                if not order_list:
                    print('Danh sách đơn hàng hiện đang trống. Không thể sửa!')
                    continue

                while True:
                    edit_order = input('Nhập vị trí muốn sửa: ').strip()
                    if not edit_order:
                        print('Không được để trống. Vui lòng nhập lại!')
                        continue
                    if not edit_order.isdigit():
                        print('Vị trí phải là một số nguyên dương! Vui lòng nhập lại.')
                        continue
                        
                    position = int(edit_order)
                    if position < 1 or position > len(order_list):
                        print(f'Vị trí không tồn tại! Hiện tại chỉ có từ 1 đến {len(order_list)}.')
                        continue
                    break
                
                index_to_edit = position - 1
                print(f'Bạn đang sửa đơn hàng ở vị trí số {position}: {order_list[index_to_edit]}')
                
                new_id = input('Nhập mã đơn hàng mới: ').strip().upper()
                while True:
                    new_status = input('Nhập trạng thái mới (PENDING|DELIVERING|COMPLETED|CANCELLED): ').strip().upper()
                    if new_status not in ["PENDING", "DELIVERING", "COMPLETED", "CANCELLED"]:
                        print('Trạng thái không hợp lệ. Vui lòng nhập lại!')
                        continue
                    break
                
                updated_order = f"{new_id} - {new_status}"
                order_list[index_to_edit] = updated_order
                print(f'Cập nhật thành công đơn hàng tại vị trí {position}!')
                print('Danh sách hiện tại: ', order_list)

            elif choose == "3":
                if not order_list:
                    print('Danh sách đơn hàng hiện đang trống. Không thể xóa!')
                    continue

                while True:
                    delete_order = input('Nhập vị trí muốn xóa: ').strip()
                    if not delete_order:
                        print('Không được để trống. Vui lòng nhập lại!')
                        continue
                    if not delete_order.isdigit():
                        print('Vị trí không hợp lệ!')
                        continue
                        
                    position = int(delete_order)
                    if position < 1 or position > len(order_list):
                        print('Không tồn tại đơn hàng ở vị trí này!')
                        continue
                    break
                
                index_to_delete = position - 1
                removed_order = order_list.pop(index_to_delete)
                print(f'Đã xóa thành công đơn hàng: {removed_order}')
            elif choose == "4":
                break
    elif choice == "3":
        pending_count = 0
        delivering_count = 0
        completed_count = 0
        cancelled_count = 0
        
        for order in order_list:
            if " - " in order:
                parts = order.split(" - ")
                status = parts[1].strip()
                
                if status == "PENDING":
                    pending_count += 1
                elif status == "DELIVERING":
                    delivering_count += 1
                elif status == "COMPLETED":
                    completed_count += 1
                elif status == "CANCELLED":
                    cancelled_count += 1
                    
        print('===== THỐNG KÊ ĐƠN HÀNG =====')
        print(f'PENDING: {pending_count}')
        print(f'DELIVERING: {delivering_count}')
        print(f'COMPLETED: {completed_count}')
        print(f'CANCELLED: {cancelled_count}')
        print(f'Tổng số đơn hàng: {len(order_list)}')
    elif choice == "4":
        print('Thoát chương trình...')
        break