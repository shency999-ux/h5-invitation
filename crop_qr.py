from PIL import Image

def crop_qr_code(input_path, output_path):
    # 打开海报图片
    img = Image.open(input_path)
    width, height = img.size
    
    # 更加精确地裁剪二维码主体部分 (排除外围边框和多余内容)
    # 二维码在原图中是一个明显的正方形区域
    left = width * 0.12
    top = height * 0.45
    right = width * 0.88
    bottom = height * 0.87
    
    # 裁剪并保存
    qr_img = img.crop((left, top, right, bottom))
    qr_img.save(output_path)
    print(f"QR code cropped and saved to {output_path}")

if __name__ == "__main__":
    crop_qr_code("/home/ubuntu/h5-invitation/assets/poster.webp", "/home/ubuntu/h5-invitation/assets/qr_only.webp")
