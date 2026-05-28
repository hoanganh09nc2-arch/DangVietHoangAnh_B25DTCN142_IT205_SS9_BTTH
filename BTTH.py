failed_branches = []
branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000] 
target_achieved = [True, True, False, True, False]

sum = 0
while True:
    choice = int(input(f"""
===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====
1. Hiển thị báo cáo doanh thu tổng hợp
2. Thống kê chi nhánh Cao nhất / Thấp nhất
3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)
4. Thoát chương trình
================================================
Nhập lựa chọn của bạn (1-4):
"""))
    match choice:
        case 4:
            print("Thoát chương trình !!")
            break

        case 1:
            print(f"""
--- BÁO CÁO DOANH THU TỔNG HỢP ---
Tên Cơ Sở               | Doanh Thu      | Trạng Thái """)
            for i in range (len(branch_names)):
                if target_achieved[i] == True:
                    status = "Đạt"
                else:
                    status = "Không Đạt"
                print(f"""
{branch_names[i]:<24}| {daily_revenues[i]:<15}| {status:<12}
""")    
                sum += daily_revenues[i]
            print(f"""
=> TỔNG DOANH THU TOÀN PHẦN : {sum}
""")
        
        case 2:
            revenue_max = max(daily_revenues)
            index_max = daily_revenues.index(revenue_max)
            revenue_min = min(daily_revenues)
            index_min = daily_revenues.index(revenue_min)

            print(f"""
--- THỐNG KÊ NỔI BẬT
- Cơ sở có doanh thu CAO NHẤT: {branch_names[index_max]} ({revenue_max})
- Cơ sở có doanh thu THẤP NHẤT: {branch_names[index_min]} ({revenue_min})
""")
        
        case 3:
            for i in range (len(target_achieved)):
                if target_achieved[i] == False:
                        failed_branches.append(branch_names[i])
            print(f"""
--- DANH SÁCH CƠ SỞ CẦN HỖ TRỢ TRA CỨU ĐƯỢC ---
{failed_branches}
""")