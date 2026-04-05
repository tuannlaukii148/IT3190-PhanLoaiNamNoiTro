from icrawler.builtin import BingImageCrawler
import os

# 1. Đường dẫn tuyệt đối đến thư mục chứa data
root_dir = r"D:\hocmaykhaipha\dataset"

# 2. Định nghĩa 5 loại nấm và từ khóa tìm kiếm (Dùng tiếng Anh để ảnh chuẩn hơn)
mushrooms = {
    "nam_huong": ["fresh shiitake mushroom", "raw shiitake"],
    "nam_kim_cham": ["fresh enoki mushroom", "raw enoki"],
    "moc_nhi": ["wood ear mushroom fungus", "raw wood ear mushroom"],
    "nam_moi": ["termite mushroom", "macrolepiota albuminosa"],
    "nam_rom": ["straw mushroom volvariella volvacea", "fresh straw mushroom"]
}

# 3. Quá trình tự động tạo thư mục và tải ảnh
for folder, keywords in mushrooms.items():
    # Tạo folder con cho từng loại nấm
    path = os.path.join(root_dir, folder)
    if not os.path.exists(path):
        os.makedirs(path)
    
    print(f"\n---> BẮT ĐẦU TẢI ẢNH CHO: {folder} <---")
    
    for keyword in keywords:
        # Cấu hình crawler: tải tối đa 200 ảnh mỗi từ khóa để trừ hao lúc lọc bỏ
        crawler = BingImageCrawler(storage={'root_dir': path})
        # icrawler mặc định chỉ lưu định dạng ảnh hợp lệ (jpg, png)
        crawler.crawl(keyword=keyword, max_num=200)

print("\nĐÃ HOÀN THÀNH! Hãy vào D:\hocmaykhaipha\dataset để kiểm tra.")