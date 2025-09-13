import requests
import os
import time
import random
from datetime import datetime

def create_image_folder():
    """创建image文件夹"""
    folder_name = datetime.now().strftime("image_%m%d_%H%M%S")
    if not os.path.exists(folder_name):
        os.makedirs(folder_name)
        print(f"已创建文件夹: {folder_name}")
    else:
        print(f"文件夹 '{folder_name}' 已存在")
    return folder_name

def get_user_input():
    """获取用户输入的URL和重复次数"""
    print("=" * 50)
    print("图片下载工具")
    print("作者: system:error")
    print("适合获取随机图片api的图片")
    print("=" * 50)
    
    # 获取URL输入
    url = input("请输入图片URL: ").strip()
    if not url:
        print("错误: URL不能为空!")
        return None, None
    
    # 获取重复次数输入
    try:
        repeat_count = int(input("请输入重复下载次数: ").strip())
        if repeat_count <= 0:
            print("错误: 重复次数必须大于0!")
            return None, None
    except ValueError:
        print("错误: 请输入有效的数字!")
        return None, None
    
    return url, repeat_count

def download_image(url, folder_path, attempt_count):
    """下载单个图片"""
    try:
        # 设置请求头，模拟浏览器访问
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        
        # 发送请求
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()  # 检查请求是否成功
        
        # 确定文件扩展名
        content_type = response.headers.get('content-type', '')
        if 'jpeg' in content_type or 'jpg' in content_type:
            extension = '.jpg'
        elif 'png' in content_type:
            extension = '.png'
        elif 'gif' in content_type:
            extension = '.gif'
        elif 'webp' in content_type:
            extension = '.webp'
        else:
            # 如果无法从Content-Type判断，尝试从URL判断
            if url.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.webp')):
                extension = os.path.splitext(url)[1]
            else:
                extension = '.jpg'  # 默认使用.jpg
        
        # 生成文件名
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"image_{timestamp}_{attempt_count}{extension}"
        filepath = os.path.join(folder_path, filename)
        
        # 保存图片
        with open(filepath, 'wb') as f:
            f.write(response.content)
        
        print(f"成功下载: {filename}")
        return True
        
    except requests.exceptions.RequestException as e:
        print(f"下载失败: {e}")
        return False
    except Exception as e:
        print(f"发生错误: {e}")
        return False

def main():
    """主函数"""
    # 创建image文件夹
    folder_path = create_image_folder()
    
    # 获取用户输入
    url, repeat_count = get_user_input()
    if url is None:
        return
    
    print("\n开始下载图片...")
    print("=" * 50)
    
    success_count = 0
    failure_count = 0
    
    # 循环下载图片
    for i in range(1, repeat_count + 1):
        print(f"正在下载第 {i}/{repeat_count} 张图片...")
        
        if download_image(url, folder_path, i):
            success_count += 1
        else:
            failure_count += 1
        
        # 如果不是最后一次下载，添加延迟
        if i < repeat_count:
            delay = random.uniform(1, 3) # 随机延迟1-3秒
            print(f"等待 {delay:.2f} 秒后继续...")
            time.sleep(delay)
    
    # 显示结果摘要
    print("=" * 50)
    print("下载完成!")
    print(f"成功: {success_count} 张")
    print(f"失败: {failure_count} 张")
    print(f"图片保存位置: {os.path.abspath(folder_path)}")

if __name__ == "__main__":
    # 检查必要的依赖
    try:
        import requests
        main()
    except ImportError:
        print("错误: 需要安装requests库")
        print("请运行: pip install requests")
        input("按Enter键退出...")