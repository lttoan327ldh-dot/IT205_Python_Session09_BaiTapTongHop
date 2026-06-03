# Dữ liệu ban đầu

branch_names = [
    "Highlands Nhà Thờ",
    "Highlands Bà Triệu",
    "Highlands Nguyễn Du",
    "Highlands Landmark 81",
    "Highlands Trần Hưng Đạo"
]

daily_revenues = [
    15500000,
    28000000,
    9200000,
    45000000,
    11000000
]

target_achieved = [
    True,
    True,
    False,
    True,
    False
]

while True:

    print("\n===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====")
    print("1. Hiển thị báo cáo doanh thu tổng hợp")
    print("2. Thống kê chi nhánh Cao nhất / Thấp nhất")
    print("3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)")
    print("4. Thoát chương trình")
    print("================================================")

    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()

    # Chức năng 1
    if choice == "1":

        print("\nBÁO CÁO DOANH THU")

        print("-" * 70)

        for i in range(len(branch_names)):

            if target_achieved[i]:
                status = "Đạt"
            else:
                status = "Không Đạt"

            print(
                f"{branch_names[i]:<30}"
                f"{daily_revenues[i]:>12} VNĐ"
                f"    {status}"
            )

        print("-" * 70)

        total_revenue = sum(daily_revenues)

        print(f"Tổng doanh thu: {total_revenue} VNĐ")

    # Chức năng 2
    elif choice == "2":

        max_revenue = max(daily_revenues)
        min_revenue = min(daily_revenues)

        max_index = daily_revenues.index(max_revenue)
        min_index = daily_revenues.index(min_revenue)

        print("\nChi nhánh doanh thu cao nhất:")
        print(
            f"{branch_names[max_index]} - {max_revenue} VNĐ"
        )

        print("\nChi nhánh doanh thu thấp nhất:")
        print(
            f"{branch_names[min_index]} - {min_revenue} VNĐ"
        )

    # Chức năng 3
    elif choice == "3":

        failed_branches = []

        for i in range(len(branch_names)):

            if target_achieved[i] == False:
                failed_branches.append(branch_names[i])

        print("\nDanh sách cơ sở không đạt chỉ tiêu:")

        print(failed_branches)

    # Chức năng 4
    elif choice == "4":

        print(
            "\nHệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt!"
        )

        break

    # Nhập menu sai
    else:

        print(
            "\n[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập lại số từ 1 đến 4!"
        )