import requests
import json
import os
import sys

# 配置测试参数
BASE_URL = "http://localhost:5000"
TEST_TIMEOUT = 30  # 超时时间（秒）

def test_health_check():
    """测试服务健康检查"""
    print("🔍 测试服务健康检查...")
    try:
        response = requests.get(f"{BASE_URL}/api/health", timeout=TEST_TIMEOUT)
        if response.status_code == 200:
            data = response.json()
            print(f"✅ 服务状态: {data}")
            return True
        else:
            print(f"❌ 健康检查失败: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ 健康检查异常: {e}")
        return False

def test_single_text_summary():
    """测试单文本摘要"""
    print("\n📝 测试单文本摘要...")
    
    test_text = """
    人工智能（AI）是计算机科学的一个分支，它企图了解智能的实质，并生产出一种新的能以人类智能相似的方式做出反应的智能机器。
    该领域的研究包括机器学习、深度学习、自然语言处理、计算机视觉等。人工智能的研究是高度技术性和专业的，各分支领域都是深入且各不相通的，因而涉及范围极广。
    人工智能的应用十分广泛，包括：机器视觉，指纹识别，人脸识别，视网膜识别，虹膜识别，掌纹识别，专家系统，自动规划，智能搜索，定理证明，博弈，自动程序设计，智能控制，机器人学，语言和图像理解，遗传编程等。
    """
    
    payload = {
        "text": test_text,
        "max_length": 100,
        "min_length": 30
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/api/text-summary", 
            json=payload, 
            timeout=TEST_TIMEOUT
        )
        
        if response.status_code == 200:
            result = response.json()
            print("✅ 单文本摘要成功:")
            print(f"   原文长度: {result['original_length']} 字符")
            print(f"   摘要长度: {result['summary_length']} 字符")
            print(f"   使用模型: {result['model']}")
            print(f"   摘要内容: {result['summary']}")
            return True
        else:
            print(f"❌ 单文本摘要失败: {response.status_code}")
            print(f"   错误信息: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ 单文本摘要异常: {e}")
        return False

def test_batch_text_summary():
    """测试批量文本摘要"""
    print("\n📊 测试批量文本摘要...")
    
    test_texts = [
        "埃菲尔铁塔是法国巴黎的标志性建筑，高324米，是世界上最高的建筑之一。",
        "人工智能正在改变我们的生活方式，从智能手机到自动驾驶汽车，无处不在。",
        "机器学习是人工智能的一个分支，它使计算机能够从数据中学习并做出预测。"
    ]
    
    payload = {
        "texts": test_texts,
        "max_length": 80,
        "min_length": 20
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/api/text-summary/batch", 
            json=payload, 
            timeout=TEST_TIMEOUT
        )
        
        if response.status_code == 200:
            result = response.json()
            print("✅ 批量文本摘要成功:")
            print(f"   总文本数: {result['total']}")
            print(f"   成功数: {result['successful']}")
            
            for i, summary_result in enumerate(result['results']):
                if summary_result['success']:
                    print(f"   文本 {i+1}: {summary_result['summary']}")
                else:
                    print(f"   文本 {i+1} 失败: {summary_result['error']}")
            return True
        else:
            print(f"❌ 批量文本摘要失败: {response.status_code}")
            print(f"   错误信息: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ 批量文本摘要异常: {e}")
        return False

def test_error_cases():
    """测试错误情况"""
    print("\n⚠️ 测试错误情况...")
    
    # 测试空文本
    print("   测试空文本...")
    try:
        response = requests.post(
            f"{BASE_URL}/api/text-summary", 
            json={"text": ""}, 
            timeout=TEST_TIMEOUT
        )
        print(f"   空文本响应: {response.status_code} - {response.json().get('error', '未知错误')}")
    except Exception as e:
        print(f"   空文本异常: {e}")
    
    # 测试过短文本
    print("   测试过短文本...")
    try:
        response = requests.post(
            f"{BASE_URL}/api/text-summary", 
            json={"text": "你好"}, 
            timeout=TEST_TIMEOUT
        )
        print(f"   过短文本响应: {response.status_code} - {response.json().get('error', '未知错误')}")
    except Exception as e:
        print(f"   过短文本异常: {e}")
    
    # 测试无效批量输入
    print("   测试无效批量输入...")
    try:
        response = requests.post(
            f"{BASE_URL}/api/text-summary/batch", 
            json={"texts": "不是列表"}, 
            timeout=TEST_TIMEOUT
        )
        print(f"   无效批量输入响应: {response.status_code} - {response.json().get('error', '未知错误')}")
    except Exception as e:
        print(f"   无效批量输入异常: {e}")

def test_long_text():
    """测试长文本摘要"""
    print("\n📄 测试长文本摘要...")
    
    long_text = """
    人工智能（Artificial Intelligence，AI）是计算机科学的一个分支，它企图了解智能的实质，并生产出一种新的能以人类智能相似的方式做出反应的智能机器。
    人工智能的研究是高度技术性和专业的，各分支领域都是深入且各不相通的，因而涉及范围极广。
    
    人工智能的历史可以追溯到20世纪50年代。1956年，在达特茅斯会议上，约翰·麦卡锡首次提出了"人工智能"这一术语。
    从那时起，人工智能经历了几次起伏，包括早期的乐观期、第一次AI寒冬、专家系统的兴起、第二次AI寒冬，以及现在的深度学习复兴。
    
    现代人工智能主要基于机器学习技术，特别是深度学习。机器学习是人工智能的一个分支，它使计算机系统能够从数据中自动学习和改进，而无需明确编程。
    深度学习是机器学习的一个子领域，它使用多层神经网络来学习数据的高层次特征。
    
    人工智能的应用已经渗透到我们生活的方方面面。在医疗领域，AI被用于疾病诊断、药物发现和个性化治疗。
    在金融领域，AI被用于风险评估、欺诈检测和算法交易。在交通领域，自动驾驶技术正在快速发展。
    在娱乐领域，推荐系统、游戏AI和内容生成都是AI的重要应用。
    
    然而，人工智能的发展也带来了一些挑战和争议。隐私问题、算法偏见、就业影响和AI安全都是当前讨论的热点话题。
    随着AI技术的不断进步，如何确保AI的发展符合人类价值观和利益，成为了一个重要的伦理和社会问题。
    
    展望未来，人工智能有望在更多领域取得突破，包括通用人工智能、量子计算与AI的结合、脑机接口等。
    这些技术的发展将进一步改变我们的生活方式，带来更多机遇和挑战。
    """
    
    payload = {
        "text": long_text,
        "max_length": 200,
        "min_length": 50
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/api/text-summary", 
            json=payload, 
            timeout=TEST_TIMEOUT
        )
        
        if response.status_code == 200:
            result = response.json()
            print("✅ 长文本摘要成功:")
            print(f"   摘要内容: {result['summary']}")
            return True
        else:
            print(f"❌ 长文本摘要失败: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ 长文本摘要异常: {e}")
        return False

def main():
    """主测试函数"""
    print("🚀 开始文本摘要API测试...")
    print(f"📡 测试地址: {BASE_URL}")
    print("=" * 50)
    
    # 测试服务是否可用
    if not test_health_check():
        print("\n❌ 服务不可用，请确保后端服务已启动")
        return
    
    # 运行各项测试
    results = []
    
    results.append(test_single_text_summary())
    results.append(test_batch_text_summary())
    results.append(test_long_text())
    test_error_cases()
    
    # 统计结果
    passed = sum(results)
    total = len(results)
    
    print("\n" + "=" * 50)
    print(f"📊 测试结果: {passed}/{total} 项测试通过")
    
    if passed == total:
        print("🎉 所有测试通过！文本摘要功能正常")
    else:
        print("⚠️ 部分测试失败，请检查配置和服务状态")

if __name__ == "__main__":
    main()