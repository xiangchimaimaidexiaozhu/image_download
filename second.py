import requests
import os
import time
import random
from datetime import datetime
import json

def create_folder(folder_name_prefix="batch_images"):
    """创建保存图片的文件夹，文件夹名包含日期"""
    date_str = datetime.now().strftime("image_%m%d_%H%M%S")
    folder_name = f"{folder_name_prefix}_{date_str}"
    if not os.path.exists(folder_name):
        os.makedirs(folder_name)
        print(f"已创建文件夹: {folder_name}")
    else:
        print(f"文件夹 '{folder_name}' 已存在")
    return folder_name

def get_urls_from_input():
    """通过用户输入获取URL列表"""
    print("=" * 50)
    print("批量图片下载工具")
    print("=" * 50)
    print("请输入图片URL列表 (输入空行结束输入):")
    print("-" * 50)
    
    urls = []
    count = 1
    
    while True:
        url = input(f"URL #{count}: ").strip()
        if not url:
            break
        urls.append(url)
        count += 1
    
    return urls

def get_urls_from_file(filename="urls.txt"):
    """从文件读取URL列表"""
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            urls = [line.strip() for line in file if line.strip()]
        return urls
    except FileNotFoundError:
        print(f"错误: 文件 '{filename}' 不存在!")
        return None
    except Exception as e:
        print(f"读取文件时出错: {e}")
        return None

def download_image(url, folder_path, filename_prefix="image"):
    """下载单个图片"""
    try:
        # 设置请求头，模拟浏览器访问
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Referer': 'https://www.google.com/',
            'Accept': 'image/webp,image/apng,image/*,*/*;q=0.8',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
        }
        
        # 发送请求
        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()  # 检查请求是否成功
        
        # 确定文件扩展名
        content_type = response.headers.get('content-type', '')
        extension = determine_extension(content_type, url)
        
        # 生成文件名
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        random_str = str(random.randint(1000, 9999))
        filename = f"{filename_prefix}_{timestamp}_{random_str}{extension}"
        filepath = os.path.join(folder_path, filename)
        
        # 保存图片
        with open(filepath, 'wb') as f:
            f.write(response.content)
        
        # 获取文件大小
        file_size = os.path.getsize(filepath)
        
        return {
            "success": True,
            "filename": filename,
            "filepath": filepath,
            "size": file_size,
            "url": url
        }
        
    except requests.exceptions.RequestException as e:
        return {
            "success": False,
            "error": str(e),
            "url": url
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "url": url
        }

def determine_extension(content_type, url):
    """根据Content-Type或URL确定文件扩展名"""
    content_type = content_type.lower()
    
    if 'jpeg' in content_type or 'jpg' in content_type:
        return '.jpg'
    elif 'png' in content_type:
        return '.png'
    elif 'gif' in content_type:
        return '.gif'
    elif 'webp' in content_type:
        return '.webp'
    elif 'svg' in content_type:
        return '.svg'
    elif 'bmp' in content_type:
        return '.bmp'
    else:
        # 如果无法从Content-Type判断，尝试从URL判断
        url_lower = url.lower()
        if url_lower.endswith('.png'):
            return '.png'
        elif url_lower.endswith('.jpg') or url_lower.endswith('.jpeg'):
            return '.jpg'
        elif url_lower.endswith('.gif'):
            return '.gif'
        elif url_lower.endswith('.webp'):
            return '.webp'
        elif url_lower.endswith('.svg'):
            return '.svg'
        elif url_lower.endswith('.bmp'):
            return '.bmp'
        else:
            # 默认使用.jpg
            return '.jpg'

def save_download_log(results, folder_path):
    """保存下载结果日志"""
    log_file = os.path.join(folder_path, "download_log.json")
    
    # 准备日志数据
    log_data = {
        "download_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "total_urls": len(results),
        "successful_downloads": sum(1 for r in results if r["success"]),
        "failed_downloads": sum(1 for r in results if not r["success"]),
        "results": results
    }
    
    # 保存日志
    with open(log_file, 'w', encoding='utf-8') as f:
        json.dump(log_data, f, ensure_ascii=False, indent=2)
    
    return log_file

def display_summary(results, folder_path):
    """显示下载结果摘要"""
    successful = sum(1 for r in results if r["success"])
    failed = len(results) - successful
    total_size = sum(r.get("size", 0) for r in results if r["success"])
    
    print("=" * 60)
    print("下载完成!")
    print("=" * 60)
    print(f"总URL数量: {len(results)}")
    print(f"成功下载: {successful}")
    print(f"失败: {failed}")
    print(f"总大小: {total_size/1024:.2f} KB ({total_size/1024/1024:.2f} MB)")
    print(f"图片保存位置: {os.path.abspath(folder_path)}")
    
    # 显示失败详情（如果有）
    if failed > 0:
        print("\n失败的URL:")
        for result in results:
            if not result["success"]:
                print(f"  - {result['url']}")
                print(f"    错误: {result['error']}")

def main():
    """主函数"""
    # 创建保存图片的文件夹
    folder_path = create_folder("batch_downloaded_images")
    
    # 选择URL输入方式
    print("请选择URL输入方式:")
    print("1. 手动输入URL")
    print("2. 从文件读取URL (默认文件: urls.txt)")
    
    choice = input("请输入选择 (1 或 2): ").strip()
    
    if choice == "2":
        filename = input("请输入文件名 (直接回车使用默认文件 urls.txt): ").strip()
        if not filename:
            filename = "urls.txt"
        
        urls = get_urls_from_file(filename)
        if urls is None:
            return
    else:
        urls = get_urls_from_input()
    
    if not urls:
        print("错误: 没有提供任何URL!")
        return
    
    print(f"\n获取到 {len(urls)} 个URL")
    print("开始下载图片...")
    print("=" * 50)
    
    results = []
    
    # 循环下载图片
    for i, url in enumerate(urls, 1):
        print(f"[{i}/{len(urls)}] 正在下载: {url}")
        
        result = download_image(url, folder_path, f"img_{i}")
        
        if result["success"]:
            print(f"  成功: {result['filename']} ({result['size']/1024:.1f} KB)")
        else:
            print(f"  失败: {result['error']}")
        
        results.append(result)
        
        # 如果不是最后一次下载，添加随机延迟
        if i < len(urls):
            delay = random.uniform(1, 3)
            print(f"  等待 {delay:.2f} 秒后继续...")
            time.sleep(delay)
        print()
    
    # 保存下载日志
    log_file = save_download_log(results, folder_path)
    
    # 显示摘要
    display_summary(results, folder_path)
    print(f"\n下载日志已保存: {log_file}")
    
    # 等待用户按键退出
    input("\n按Enter键退出...")

if __name__ == "__main__":
    # 检查必要的依赖
    try:
        import requests
        main()
    except ImportError:
        print("错误: 需要安装requests库")
        print("请运行: pip install requests")
        input("按Enter键退出...")