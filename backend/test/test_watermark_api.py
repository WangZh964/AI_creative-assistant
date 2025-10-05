import requests
import json
import base64
import os
from pathlib import Path

# API基础URL
API_BASE_URL = "http://localhost:5000"

def test_detect_watermark_regions():
    """测试水印区域检测"""
    print("🧪 测试水印区域检测...")
    
    # 创建一个简单的测试图片（使用base64编码的小图片）
    test_image = """data:image/jpeg;base64,/9j/4AAQSkZJRgABAQEAYABgAAD/2wBDAAEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQH/2wBDAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQH/wAARCAABAAEDASIAAhEBAxEB/8QAFQABAQAAAAAAAAAAAAAAAAAAAAv/xAAUEAEAAAAAAAAAAAAAAAAAAAAA/8QAFQEBAQAAAAAAAAAAAAAAAAAAAAX/xAAUEQEAAAAAAAAAAAAAAAAAAAAA/9oADAMBAAIRAxEAPwA/AB8A"""
    
    try:
        response = requests.post(
            f"{API_BASE_URL}/api/watermark/detect-regions",
            json={"image": test_image}
        )
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ 检测成功: 找到 {data['count']} 个区域")
            print(f"📍 区域: {data['regions']}")
            return True
        else:
            print(f"❌ 检测失败: {response.status_code} - {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ 检测异常: {e}")
        return False

def test_remove_watermark_image():
    """测试图片去水印"""
    print("🧪 测试图片去水印...")
    
    # 使用相同的测试图片
    test_image = """data:image/jpeg;base64,/9j/4AAQSkZJRgABAQEAYABgAAD/2wBDAAEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQH/2wBDAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQH/wAARCAABAAEDASIAAhEBAxEB/8QAFQABAQAAAAAAAAAAAAAAAAAAAAv/xAAUEAEAAAAAAAAAAAAAAAAAAAAA/8QAFQEBAQAAAAAAAAAAAAAAAAAAAAX/xAAUEQEAAAAAAAAAAAAAAAAAAAAA/9oADAMBAAIRAxEAPwA/AB8A"""
    
    # 使用一个模拟的水印区域
    mask_coords = [[10, 10], [50, 30]]
    
    try:
        response = requests.post(
            f"{API_BASE_URL}/api/watermark/remove-image",
            json={
                "image": test_image,
                "mask_coords": mask_coords
            }
        )
        
        if response.status_code == 200:
            data = response.json()
            print("✅ 去水印成功")
            print(f"📊 结果大小: {len(data['image'])} 字符")
            return True
        else:
            print(f"❌ 去水印失败: {response.status_code} - {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ 去水印异常: {e}")
        return False

def test_health_check():
    """测试服务健康检查"""
    print("🩺 测试服务状态...")
    
    try:
        response = requests.get(f"{API_BASE_URL}/api/video/results")
        if response.status_code == 200:
            print("✅ 服务运行正常")
            return True
        else:
            print(f"❌ 服务异常: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ 服务连接失败: {e}")
        return False

def main():
    """运行所有测试"""
    print("🚀 开始测试去水印API...")
    print("=" * 50)
    
    # 检查服务是否启动
    if not test_health_check():
        print("请确保后端服务已启动: python app.py")
        return
    
    # 运行测试
    results = []
    
    results.append(test_detect_watermark_regions())
    results.append(test_remove_watermark_image())
    
    print("\n" + "=" * 50)
    print("📊 测试结果汇总:")
    
    if all(results):
        print("🎉 所有测试通过！去水印API工作正常")
    else:
        print("⚠️  部分测试失败，请检查错误信息")
        
    print(f"通过率: {sum(results)}/{len(results)} ({sum(results)/len(results)*100:.1f}%)")

if __name__ == "__main__":
    main()