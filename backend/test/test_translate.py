import requests
import json
import time

def quick_test():
    """快速测试核心功能"""
    base_url = "http://localhost:5000"
    
    print("🔍 快速测试开始...")
    
    # 1. 测试服务健康状态
    try:
        response = requests.get(f"{base_url}/api/health", timeout=5)
        if response.status_code == 200:
            print("✅ 服务运行正常")
        else:
            print("❌ 服务异常")
            return False
    except Exception as e:
        print(f"❌ 无法连接服务: {e}")
        print("请确保已运行: python app.py")
        return False
    
    # 2. 测试翻译功能
    print("\n🌐 测试翻译...")
    try:
        response = requests.post(f"{base_url}/api/translate", 
            json={
                "text": "Hello world!",
                "source_lang": "en",
                "target_lang": "zh"
            },
            timeout=10
        )
        
        if response.status_code == 200:
            result = response.json()
            if result.get('success'):
                print(f"✅ 翻译成功: {result['translated_text']}")
            else:
                print(f"❌ 翻译失败: {result.get('error')}")
        else:
            print(f"❌ 翻译接口错误: {response.status_code}")
    except Exception as e:
        print(f"❌ 翻译测试失败: {e}")
    
    # 3. 测试文本生图配置
    print("\n🎨 测试文本生图配置...")
    try:
        response = requests.get(f"{base_url}/api/generate-image/sizes")
        if response.status_code == 200:
            result = response.json()
            sizes = result.get('sizes', [])
            print(f"✅ 支持尺寸: {', '.join(sizes)}")
        else:
            print(f"❌ 获取尺寸失败: {response.status_code}")
    except Exception as e:
        print(f"❌ 生图配置测试失败: {e}")
    
    # 4. 测试支持的语言
    print("\n🗣️ 测试支持语言...")
    try:
        response = requests.get(f"{base_url}/api/translate/languages")
        if response.status_code == 200:
            result = response.json()
            languages = result.get('languages', {})
            print(f"✅ 支持 {len(languages)} 种语言")
            print("主要语言: zh, en, ja, ko, fr, de, es, ru")
        else:
            print(f"❌ 获取语言失败: {response.status_code}")
    except Exception as e:
        print(f"❌ 语言测试失败: {e}")
    
    print("\n🎉 快速测试完成！")
    print("\n使用说明:")
    print("1. 完整测试: python test_text_image_translate.py")
    print("2. 前端测试: 访问 http://localhost:5173 查看 TextToImage 页面")
    
    return True

if __name__ == "__main__":
    quick_test()