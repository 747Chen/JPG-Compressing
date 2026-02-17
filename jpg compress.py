import os
from pathlib import Path
from PIL import Image
import pillow_heif


def compress_jpg_images(quality=65, max_dimension=None):
    """
    压缩桌面上的JPG图像

    参数:
    quality: 压缩质量 (1-100), 推荐85以保证质量
    max_dimension: 最大尺寸限制(像素), None表示保持原尺寸
    """
    # 获取桌面路径
    desktop = Path.home() / "Desktop"

    # 创建压缩后的文件夹
    output_folder = desktop / "compressed_images"
    output_folder.mkdir(exist_ok=True)

    # 支持的图像格式
    image_extensions = {'.jpg', '.jpeg', '.JPG', '.JPEG'}

    # 统计信息
    total_original_size = 0
    total_compressed_size = 0
    processed_count = 0

    print(f"开始处理桌面图像...")
    print(f"压缩质量: {quality}")
    print(f"输出文件夹: {output_folder}\n")

    # 遍历桌面所有JPG文件
    for file_path in desktop.iterdir():
        if file_path.suffix in image_extensions and file_path.is_file():
            try:
                # 打开图像
                img = Image.open(file_path)

                # 转换为RGB模式(如果是RGBA或其他模式)
                if img.mode != 'RGB':
                    img = img.convert('RGB')

                # 调整尺寸(如果指定了max_dimension)
                if max_dimension:
                    img.thumbnail((max_dimension, max_dimension), Image.Resampling.LANCZOS)

                # 输出文件路径
                output_path = output_folder / file_path.name

                # 保存压缩后的图像
                img.save(
                    output_path,
                    'JPEG',
                    quality=quality,
                    optimize=True,  # 启用优化
                    progressive=True  # 渐进式JPEG
                )

                # 统计文件大小
                original_size = file_path.stat().st_size
                compressed_size = output_path.stat().st_size
                compression_ratio = (1 - compressed_size / original_size) * 100

                total_original_size += original_size
                total_compressed_size += compressed_size
                processed_count += 1

                print(f"✓ {file_path.name}")
                print(f"  原始大小: {original_size / 1024:.1f} KB")
                print(f"  压缩后: {compressed_size / 1024:.1f} KB")
                print(f"  压缩率: {compression_ratio:.1f}%\n")

            except Exception as e:
                print(f"✗ 处理失败 {file_path.name}: {str(e)}\n")

    # 输出总结
    if processed_count > 0:
        total_compression = (1 - total_compressed_size / total_original_size) * 100
        print("=" * 50)
        print(f"处理完成!")
        print(f"总共处理: {processed_count} 个文件")
        print(f"原始总大小: {total_original_size / 1024 / 1024:.2f} MB")
        print(f"压缩后总大小: {total_compressed_size / 1024 / 1024:.2f} MB")
        print(f"总压缩率: {total_compression:.1f}%")
        print(f"节省空间: {(total_original_size - total_compressed_size) / 1024 / 1024:.2f} MB")
    else:
        print("桌面上没有找到JPG图像文件")


if __name__ == "__main__":
    # 使用方式:
    # 方案1: 高质量压缩 (推荐)
    #compress_jpg_images(quality=85)

    # 方案2: 更激进的压缩
    compress_jpg_images(quality=65)

    # 方案3: 压缩+缩小尺寸 (适合大图)
    # compress_jpg_images(quality=85, max_dimension=2048)
