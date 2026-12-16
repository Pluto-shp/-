import os
import base64
from io import BytesIO
from PIL import Image

# --- 配置：根据需求调整 ---
# 轮廓图和粒子图不需要很大，大幅压缩可提升性能
MAX_SIZE = 800
QUALITY = 65


def process_img(path):
    ext = os.path.splitext(path)[1].lower()
    img = Image.open(path)

    # 等比例缩小
    if img.width > MAX_SIZE or img.height > MAX_SIZE:
        img.thumbnail((MAX_SIZE, MAX_SIZE), Image.Resampling.LANCZOS)

    buffer = BytesIO()
    # 保持透明度用PNG，背景图用JPEG减小体积
    fmt = 'PNG' if ext == '.png' else 'JPEG'
    img.save(buffer, format=fmt, quality=QUALITY, optimize=True)

    b64_data = base64.b64encode(buffer.getvalue()).decode()
    return f"data:image/{fmt.lower()};base64,{b64_data}"


def main():
    exts = {'.png', '.jpg', '.jpeg', '.webp'}
    files = [f for f in os.listdir('.') if os.path.splitext(f)[
        1].lower() in exts]

    with open("assets.js", "w", encoding="utf-8") as f:
        f.write("const ASSETS_BASE64 = {\n")
        for file in files:
            var_name = os.path.splitext(file)[0].replace(' ', '_')
            print(f"正在压缩处理: {file}")
            f.write(f"    '{var_name}': \"{process_img(file)}\",\n")
        f.write("};")
    print("\n✅ assets.js 已生成！")


if __name__ == "__main__":
    main()
