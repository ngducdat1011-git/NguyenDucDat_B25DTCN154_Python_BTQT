import json
import os

# Khởi tạo danh sách sinh viên rỗng
students = []

# Hàm hỗ trợ: Phân loại học lực
def phan_loai_hoc_luc(diem_tb):
    if diem_tb < 5.0:
        return "Yếu"
    elif 5.0 <= diem_tb < 7.0:
        return "TB"
    elif 7.0 <= diem_tb < 8.0:
        return "Khá"
    else:
        return "Giỏi"

# Vòng lặp menu chính
while True:
    print("+--------------------------------------------------+")
    print("|          HỆ THỐNG QUẢN LÝ SINH VIÊN              |")
    print("+--------------------------------------------------+")
    print("| 1. Hiển thị danh sách sinh viên                  |")
    print("| 2. Thêm mới sinh viên                            |")
    print("| 3. Cập nhật thông tin sinh viên                  |")
    print("| 4. Xoá sinh viên                                 |")
    print("| 5. Tìm kiếm sinh viên                            |")
    print("| 6. Sắp xếp danh sách sinh viên                   |")
    print("| 7. Thống kê điểm TB                              |")
    print("| 8. Liệt kê SV có điểm TB cao nhất / thấp nhất    |")
    print("| 9. Phân loại học lực sinh viên                   |")
    print("| 10. Thoát                                        |")
    print("+--------------------------------------------------+")
    
    choice = input("> Nhập lựa chọn (1-10): ").strip()

    match choice:
        
        # Chức năng 1: Hiển thị danh sách sinh viên (Load từ file data.json)
        case "1":
            print()
            if len(students) == 0:
                # Nếu list đang trống, thử đọc từ file json có sẵn
                if os.path.exists("data.json"):
                    with open("data.json", "r", encoding="utf-8") as f:
                        students = json.load(f)
                    print("[!] Đã nạp dữ liệu từ file data.json thành công.")
                else:
                    print("Danh sách hiện đang trống và không tìm thấy file data.json.")
            
            if len(students) > 0:
                print(f"| {'MÃ SV':<8} | {'TÊN SINH VIÊN':<20} | {'TOÁN':<5} | {'LÝ':<5} | {'HÓA':<5} | {'ĐIỂM TB':<8} | {'XẾP LOẠI':<10} |")
                print("-" * 80)
                for sv in students:
                    print(f"| {sv['ma_sv']:<8} | {sv['ten_sv']:<20} | {sv['toan']:<5} | {sv['ly']:<5} | {sv['hoa']:<5} | {sv['diem_tb']:<8.2f} | {sv['xep_loai']:<10} |")
            print()

        # Chức năng 2: Thêm mới sinh viên
        case "2":
            print()
            while True:
                ma_sv = input("- Nhập Mã SV: ").strip().upper()
                
                # Kiểm tra trùng lặp
                is_duplicate = False
                for sv in students:
                    if sv['ma_sv'] == ma_sv:
                        is_duplicate = True
                        break
                        
                if is_duplicate:
                    print("  [!] Mã SV đã tồn tại. Vui lòng nhập mã khác!")
                elif ma_sv == "":
                    print("  [!] Mã SV không được để trống!")
                else:
                    break

            ten_sv = input("- Nhập Tên SV: ").strip().title()

            # Vòng lặp nhập điểm có bẫy lỗi ValueError (Tránh crash khi nhập chữ)
            while True:
                try:
                    toan = float(input("- Nhập điểm Toán (0-10): "))
                    ly = float(input("- Nhập điểm Lý (0-10): "))
                    hoa = float(input("- Nhập điểm Hóa (0-10): "))
                    
                    if 0 <= toan <= 10 and 0 <= ly <= 10 and 0 <= hoa <= 10:
                        break
                    else:
                        print("  [!] Điểm phải nằm trong khoảng từ 0 đến 10. Vui lòng nhập lại!")
                except ValueError:
                    print("  [!] Dữ liệu không hợp lệ. Vui lòng chỉ nhập số!")

            # Xử lý tính toán
            diem_tb = round((toan + ly + hoa) / 3, 2)
            xep_loai = phan_loai_hoc_luc(diem_tb)
            
            # Tạo Dictionary và thêm vào List
            new_student = {
                "ma_sv": ma_sv,
                "ten_sv": ten_sv,
                "toan": toan,
                "ly": ly,
                "hoa": hoa,
                "diem_tb": diem_tb,
                "xep_loai": xep_loai
            }
            students.append(new_student)
            print("=> Đã thêm mới sinh viên thành công!")
            print()

        # Chức năng 3: Cập nhật sinh viên
        case "3":
            print()
            search_id = input("- Nhập Mã SV cần cập nhật: ").strip().upper()
            found_index = -1
            
            for i in range(len(students)):
                if students[i]['ma_sv'] == search_id:
                    found_index = i
                    break
                    
            if found_index == -1:
                print("[!] Không tìm thấy sinh viên mang mã này.")
            else:
                print(f"Đang cập nhật điểm cho SV: {students[found_index]['ten_sv']}")
                while True:
                    try:
                        new_toan = float(input("  - Nhập điểm Toán mới: "))
                        new_ly = float(input("  - Nhập điểm Lý mới: "))
                        new_hoa = float(input("  - Nhập điểm Hóa mới: "))
                        
                        if 0 <= new_toan <= 10 and 0 <= new_ly <= 10 and 0 <= new_hoa <= 10:
                            break
                        else:
                            print("    [!] Điểm phải nằm trong khoảng từ 0 đến 10!")
                    except ValueError:
                        print("    [!] Dữ liệu không hợp lệ. Vui lòng nhập số!")
                        
                # Cập nhật Dictionary
                students[found_index]['toan'] = new_toan
                students[found_index]['ly'] = new_ly
                students[found_index]['hoa'] = new_hoa
                students[found_index]['diem_tb'] = round((new_toan + new_ly + new_hoa) / 3, 2)
                students[found_index]['xep_loai'] = phan_loai_hoc_luc(students[found_index]['diem_tb'])
                print("=> Đã cập nhật thành công!")
            print()

        # Chức năng 4: Xoá sinh viên
        case "4":
            print()
            search_id = input("- Nhập Mã SV cần xóa: ").strip().upper()
            found_index = -1
            
            for i in range(len(students)):
                if students[i]['ma_sv'] == search_id:
                    found_index = i
                    break
                    
            if found_index == -1:
                print("[!] Không tìm thấy sinh viên mang mã này.")
            else:
                confirm = input(f"Bạn có chắc muốn xóa sinh viên {students[found_index]['ten_sv']}? (y/n): ").strip().lower()
                if confirm == 'y':
                    deleted_sv = students.pop(found_index)
                    print(f"=> Đã xóa sinh viên {deleted_sv['ten_sv']} khỏi danh sách.")
                else:
                    print("=> Đã hủy thao tác xóa.")
            print()

        # Chức năng 5: Tìm kiếm sinh viên
        case "5":
            print()
            keyword = input("- Nhập Mã SV hoặc Tên SV cần tìm: ").strip().lower()
            found_list = []
            
            for sv in students:
                # Kiểm tra tương đối (substring) bằng toán tử 'in'
                if keyword in sv['ma_sv'].lower() or keyword in sv['ten_sv'].lower():
                    found_list.append(sv)
                    
            if len(found_list) == 0:
                print("Không tìm thấy kết quả phù hợp.")
            else:
                print("--- KẾT QUẢ TÌM KIẾM ---")
                for sv in found_list:
                    print(f"Mã: {sv['ma_sv']} | Tên: {sv['ten_sv']} | Điểm TB: {sv['diem_tb']} | Xếp loại: {sv['xep_loai']}")
            print()

        # Chức năng 6: Sắp xếp danh sách sinh viên
        case "6":
            print()
            print("  1. Sắp xếp theo Điểm TB giảm dần")
            print("  2. Sắp xếp theo Tên tăng dần (A-Z)")
            sort_choice = input("  > Chọn cách sắp xếp (1-2): ").strip()
            
            if sort_choice == "1":
                # Sử dụng cú pháp lambda để chỉ định khóa sắp xếp
                students.sort(key=lambda x: x['diem_tb'], reverse=True)
                print("=> Đã sắp xếp danh sách theo Điểm TB giảm dần.")
            elif sort_choice == "2":
                # Tách chuỗi tên bằng khoảng trắng và lấy từ cuối cùng (Tên thật) để sắp xếp
                students.sort(key=lambda x: x['ten_sv'].split()[-1])
                print("=> Đã sắp xếp danh sách theo Tên tăng dần (A-Z).")
            else:
                print("Lựa chọn không hợp lệ.")
            print()

        # Chức năng 7: Thống kê điểm TB
        case "7":
            print()
            count_gioi = 0
            count_kha = 0
            count_tb = 0
            count_yeu = 0
            
            for sv in students:
                if sv['xep_loai'] == "Giỏi": count_gioi += 1
                elif sv['xep_loai'] == "Khá": count_kha += 1
                elif sv['xep_loai'] == "TB": count_tb += 1
                elif sv['xep_loai'] == "Yếu": count_yeu += 1
                
            print("--- BẢNG THỐNG KÊ XẾP LOẠI ---")
            print(f"- Giỏi       : {count_gioi} sinh viên")
            print(f"- Khá        : {count_kha} sinh viên")
            print(f"- Trung bình : {count_tb} sinh viên")
            print(f"- Yếu        : {count_yeu} sinh viên")
            print()

        # Chức năng 8: Liệt kê SV có điểm TB cao nhất / thấp nhất
        case "8":
            print()
            if len(students) == 0:
                print("Danh sách đang trống.")
            else:
                # Dùng list comprehension & hàm max/min để tìm điểm cực đại, cực tiểu
                max_score = max([sv['diem_tb'] for sv in students])
                min_score = min([sv['diem_tb'] for sv in students])
                
                print(f"--- DANH SÁCH SINH VIÊN CÓ ĐIỂM TB CAO NHẤT ({max_score}) ---")
                for sv in students:
                    if sv['diem_tb'] == max_score:
                        print(f"  + {sv['ma_sv']} - {sv['ten_sv']}")
                        
                print(f"\n--- DANH SÁCH SINH VIÊN CÓ ĐIỂM TB THẤP NHẤT ({min_score}) ---")
                for sv in students:
                    if sv['diem_tb'] == min_score:
                        print(f"  + {sv['ma_sv']} - {sv['ten_sv']}")
            print()

        # Chức năng 9: Phân loại học lực (Gom nhóm sinh viên theo học lực để hiển thị)
        case "9":
            print()
            if len(students) == 0:
                print("Danh sách đang trống.")
            else:
                print("--- DANH SÁCH THEO PHÂN LOẠI HỌC LỰC ---")
                categories = ["Giỏi", "Khá", "TB", "Yếu"]
                
                for cat in categories:
                    print(f"\n* NHÓM {cat.upper()}:")
                    has_student = False
                    for sv in students:
                        if sv['xep_loai'] == cat:
                            print(f"  - {sv['ma_sv']} | {sv['ten_sv']} | ĐTB: {sv['diem_tb']}")
                            has_student = True
                    if not has_student:
                        print("  (Không có sinh viên nào)")
            print()

        # Chức năng 10: Thoát
        case "10":
            print()
            print("Đã đóng hệ thống. Tạm biệt!")
            print()
            break

        case _:
            print()
            print("[!] Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 10!")
            print()