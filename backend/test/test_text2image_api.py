#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试新的ModelScope API文本生图功能
"""

import requests
import json
import time

def test_api_health():
    """测试API健康状态"""
    try:
        response = requests.get('http://localhost:5000/api/health')
        print("✅ API健康检查通过")
        return True
    except Exception as e:
        print(f"❌ API健康检查失败: {e}")
        return False

def test_get_sizes():
    """测试获取支持的尺寸"""
    try:
        response = requests.get('http://localhost:5000/api/generate-image/sizes')
        data = response.json()
        print("✅ 获取尺寸列表成功:")
        for size in data['sizes']:
            print(f"   - {size}")
        return True
    except Exception as e:
        print(f"❌ 获取尺寸失败: {e}")
        return False

def test_get_styles():
    """测试获取支持的风格"""
    try:
        response = requests.get('http://localhost:5000/api/generate-image/styles')
        data = response.json()
        print("✅ 获取风格列表成功:")
        for style in data['styles']:
            print(f"   - {style}")
        return True
    except Exception as e:
        print(f"❌ 获取风格失败: {e}")
        return False

def test_generate_image():
    """测试生成图片"""
    test_cases = [
        {
            "prompt": "一只可爱的橘猫在花园里晒太阳",
            "size": "512x512",
            "num_images": 1,
            "style": "photographic"
        },
        {
            "prompt": "未来城市的夜景，霓虹灯闪烁，赛博朋克风格",
            "size": "768x512",
            "num_images": 1,
            "style": "digital-art"
        },
        {
            "prompt": "古风山水画，水墨风格，远山近水",
            "size": "512x768",
            "num_images": 1,
            "style": "oil-painting"
        }
    ]
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n🎨 测试案例 {i}: {test_case['prompt']}")
        
        try:
            response = requests.post(
                'http://localhost:5000/api/generate-image',
                json=test_case,
                headers={'Content-Type': 'application/json'}
            )
            
            data = response.json()
            
            if data.get('success'):
                print(f"   ✅ 生成成功！")
                print(f"   📊 生成数量: {len(data['images'])}")
                print(f"   🖼️  尺寸: {data['size']}")
                print(f"   🎭 风格: {data['style']}")
                
                # 保存图片（可选）
                if data['images']:
                    import base64
                    from PIL import Image
                    from io import BytesIO
                    
                    img_data = data['images'][0]['url'].split(',')[1]
                    img_bytes = base64.b64decode(img_data)
                    img = Image.open(BytesIO(img_bytes))
                    filename = f"test_result_{i}.png"
                    img.save(filename)
                    print(f"   💾 已保存为: {filename}")
                    
            else:
                print(f"   ❌ 生成失败: {data.get('error', '未知错误')}")
                
        except Exception as e:
            print(f"   ❌ 请求失败: {e}")
        
        # 间隔一下避免请求过快
        time.sleep(2)

def test_error_handling():
    """测试错误处理"""
    print("\n🧪 测试错误处理...")
    
    # 测试空提示词
    try:
        response = requests.post(
            'http://localhost:5000/api/generate-image',
            json={"prompt": ""},
            headers={'Content-Type': 'application/json'}
        )
        data = response.json()
        if response.status_code == 400 and 'error' in data:
            print("   ✅ 空提示词错误处理正常")
        else:
            print("   ❌ 空提示词错误处理异常")
    except Exception as e:
        print(f"   ❌ 错误处理测试失败: {e}")

def main():
    """主测试函数"""
    print("🚀 开始测试ModelScope API文本生图功能...\n")
    
    # 检查API是否运行
    if not test_api_health():
        print("\n⚠️  请确保后端服务已启动: python app.py")
        return
    
    # 运行各项测试
    test_get_sizes()
    test_get_styles()
    test_generate_image()
    test_error_handling()
    
    print("\n✨ 测试完成！")

if __name__ == "__main__":
    main()