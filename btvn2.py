shop_name = ""
product_name = ""
product_desc = ""
category_name = ""
keywords_str = ""
promo_codes_str = ""

while True:
    print("+=========================================================+")
    print("|        HỆ THỐNG QUẢN LÝ NỘI DUNG SẢN PHẨM SHOPPEE       |")
    print("+=========================================================+")
    print("|  1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê       |")
    print("|  2. Chuẩn hóa tên shop                                  |")
    print("|  3. Kiểm tra mã giảm giá hợp lệ                         |")
    print("|  4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm   |")
    print("|  5. Thoát chương trình                                  |")
    print("+=========================================================+")
    
    menu_choice = input("> Mời bạn chọn chức năng (1-5): ").strip()
    
    if not menu_choice.isdigit() or int(menu_choice) < 1 or int(menu_choice) > 5:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue
        
    choice = int(menu_choice)
    
    if choice == 1:
        temp_shop = input("Nhập tên shop: ").strip()
        if not temp_shop:
            print("Tên shop không được bỏ trống")
            continue
            
        temp_product = input("Nhập tên sản phẩm: ").strip()
        
        temp_desc = input("Nhập mô tả sản phẩm: ").strip()
        if not temp_desc:
            print("Mô tả sản phẩm không được rỗng")
            continue
            
        temp_category = input("Nhập danh mục sản phẩm: ").strip()
        temp_keywords = input("Nhập danh sách từ khóa (cách nhau bởi dấu phẩy): ").strip()
        
        shop_name = temp_shop
        product_name = temp_product
        product_desc = temp_desc
        category_name = temp_category
        keywords_str = temp_keywords
        
        clean_product_name = product_name.title()
        clean_category = category_name.lower()
        keyword_count = len(keywords_str.split(",")) if keywords_str else 0
        
        print("\n--- BÁO CÁO THỐNG KÊ SẢN PHẨM ---")
        print(f"Tên shop       : {shop_name}")
        print(f"Tên sản phẩm   : {clean_product_name}")
        print(f"Mô tả sản phẩm : {product_desc}")
        print(f"Độ dài mô tả   : {len(product_desc)} ký tự")
        print(f"Danh mục       : {clean_category}")
        print(f"Từ khóa        : {keywords_str}")
        print(f"Số lượng từ khóa: {keyword_count}")
        print(f"Mô tả (Thường) : {product_desc.lower()}")
        print(f"Mô tả (Hoa)    : {product_desc.upper()}")

    elif choice == 2:
        if not shop_name:
            print("[CẢNH BÁO] Vui lòng chạy Chức năng 1 để nhập dữ liệu sản phẩm trước!")
            continue
            
        slug_name = shop_name.lower().replace(" ", "-")
        
        if not slug_name.startswith("shop-"):
            slug_name = "shop-" + slug_name
            
        print(f"Tên shop ban đầu: \"{shop_name}\"")
        print(f"Tên shop sau khi được chuẩn hóa: \"{slug_name}\"")
        shop_name = slug_name # Cập nhật lại tên shop đã chuẩn hóa vào hệ thống

    elif choice == 3:
        if not shop_name:
            print("[CẢNH BÁO] Vui lòng chạy Chức năng 1 để nhập dữ liệu sản phẩm trước!")
            continue
            
        promo_code = input("Nhập mã giảm giá cần kiểm tra: ") # Không strip để bắt bẫy khoảng trắng
        
        if not promo_code:
            print("Mã giảm giá không được rỗng")
        elif " " in promo_code:
            print("Mã giảm giá không được chứa khoảng trắng")
        elif len(promo_code) < 6 or len(promo_code) > 12:
            print("Mã giảm giá phải có độ dài từ 6 đến 12 ký tự")
        elif not promo_code.isupper():
            print("Mã giảm giá phải được viết hoa toàn bộ")
        elif not promo_code.isalnum():
            print("Mã giảm giá chỉ được chứa chữ cái và chữ số")
        elif not promo_code.startswith("SALE"):
            print("Mã giảm giá phải bắt đầu bằng chuỗi SALE")
        else:
            print("Mã giảm giá hợp lệ")
            if promo_codes_str:
                promo_codes_str += f", {promo_code}"
            else:
                promo_codes_str = promo_code
            print(f"Danh sách mã giảm giá hiện tại: {promo_codes_str}")

    elif choice == 4:
        if not product_desc:
            print("[CẢNH BÁO] Vui lòng chạy Chức năng 1 để nhập dữ liệu sản phẩm trước!")
            continue
            
        search_word = input("Từ khóa cần tìm: ").strip()
        replace_word = input("Từ khóa thay thế: ").strip()
        
        if search_word in product_desc:
            count_appearances = product_desc.count(search_word)
            product_desc = product_desc.replace(search_word, replace_word)
            
            print(f"Số lần xuất hiện của từ khóa: {count_appearances}")
            print(f"Mô tả sau khi thay thế:\n{product_desc}")
        else:
            print(f"Không tìm thấy từ khóa '{search_word}' trong mô tả sản phẩm.")

    elif choice == 5:
        print("Thoát chương trình")
        break