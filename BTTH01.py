while True:
    print("\nHỆ THÔNG QUẢN LÝ NỘI DUNG TIKTOK\n"
    "1. Nhập và phân tích thông tin video\n"
    "2. Chuẩn hóa tên tài khoản\n"
    "3. Kiểm tra tính hợp lệ của hashtag\n"
    "4. Tìm kiểm và thay thể từ khóa trong mô tả\n"
    "5. Thoát chương trình")
    choice = input("> Mời bạn chọn chức năng (1-5): ")

    match choice:
        case "1":
            username = input("Nhập tên tài khoản: ")
            title = input("Nhập tiêu đề video: ")
            description = input("Nhập mô tả video: ")
            hashtags = input("Nhập danh sách hashtag, cách nhau bởi dấu phẩy): ")
            hashtags_list = ", ".join(hashtags.replace(" ", "").split(","))

            print("\nBÁO CÁO THỐNG KÊ")
            print("Tên tài khoản sau khi loại bỏ khoảng trắng đầu và cuối:", username.strip())
            print("Tiêu đề sau khi loại bỏ khoảng trắng đầu và cuối, viết hoa chữ cái đầu mỗi từ:", title.title().strip())
            print("Mô tả sau khi loại bỏ khoảng trắng đầu và cuối:", description.strip())
            print("Độ dài mô tả video:", len(description))
            print("Số lượng từ trong mô tả video:", len(description.split()))
            print("Danh sách hashtag sau khi chuẩn hóa khoảng trắng:", hashtags_list)
            print("Số lượng hashtag:", hashtags_list.count(",") + 1)
            print("Mô tả video được chuyển toàn bộ sang chữ thường:", description.lower())
            print("Mô tả video được chuyển toàn bộ sang chữ hoa:", description.upper())

        case "2":
            print("Tên tài khoản ban đầu:", username)
            print(f"Tên tài khoản sau khi được chuẩn hoá: @{username.lower()}")

        case "3":
            hashtag = input("Nhập hashtag: ").strip()
            if hashtag == "":
                print("Hashtag không được rỗng")
            elif not hashtag.startswith("#"):
                print("Hashtag phải bắt đầu bằng ký tự #")
            elif len(hashtag) < 2:
                print("Hashtag phải có ít nhất 2 ký tự")
            elif " " in hashtag:
                print("Hashtag không được chứa khoảng trắng")
            elif not hashtag[1:].replace("_", "").isalnum():
                print("Hashtag chỉ được chứa chữ cái, chữ số hoặc dấu gạch dưới sau ký tự #")
            else:
                print("Hashtag hợp lệ")

        case "4":
            searched_keyword = input("Từ khóa cần tìm: ")
            alternative_keyword = input("Từ khóa thay thế: ")
            if searched_keyword in description:
                description_new = description.replace(searched_keyword, alternative_keyword)
                print("Mô tả sau khi thay thế:", description_new)
                print(description.count(searched_keyword))
            else: print("Không tìm thấy từ khóa!")

        case "5":
            print("Thoát chương trình")
            break

        case _:
            print("Lựa chọn không hợp lệ! Nhập lại!\n")