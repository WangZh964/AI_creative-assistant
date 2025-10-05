import requests
import json
import time
import os
from typing import Dict

class EmotionAnalysisTester:
    def __init__(self, base_url: str = "http://localhost:5000"):
        self.base_url = base_url
        self.session = requests.Session()
        
    def test_service_status(self) -> bool:
        """测试服务状态"""
        try:
            response = self.session.get(f"{self.base_url}/api/emotion-analysis/status")
            if response.status_code == 200:
                data = response.json()
                print("✅ 服务状态检查通过")
                print(f"   可用性: {data.get('available')}")
                print(f"   消息: {data.get('message')}")
                return data.get('available', False)
            else:
                print(f"❌ 服务状态检查失败: HTTP {response.status_code}")
                return False
        except Exception as e:
            print(f"❌ 服务状态检查异常: {str(e)}")
            return False
    
    def test_model_info(self) -> bool:
        """测试获取模型信息"""
        try:
            response = self.session.get(f"{self.base_url}/api/emotion-analysis/model-info")
            if response.status_code == 200:
                data = response.json()
                print("✅ 模型信息获取成功")
                print(f"   模型: {data.get('model_name')}")
                print(f"   任务: {data.get('task')}")
                print(f"   支持语言: {', '.join(data.get('supported_languages', []))}")
                return True
            else:
                print(f"❌ 模型信息获取失败: HTTP {response.status_code}")
                return False
        except Exception as e:
            print(f"❌ 模型信息获取异常: {str(e)}")
            return False
    
    def test_single_analysis(self) -> bool:
        """测试单个文本情感分析"""
        test_cases = [
            "今天天气真好，我很开心！",
            "这个产品质量太差了，我很失望",
            "一般般吧，没什么特别的",
            "I love this product, it's amazing!",
            "This is terrible, I hate it."
        ]
        
        all_passed = True
        for text in test_cases:
            try:
                payload = {"text": text}
                response = self.session.post(
                    f"{self.base_url}/api/emotion-analysis",
                    json=payload,
                    headers={"Content-Type": "application/json"}
                )
                
                if response.status_code == 200:
                    data = response.json()
                    if data.get("success"):
                        print(f"✅ 单文本分析成功: '{text[:20]}...'")
                        print(f"   情感: {data.get('emotion')}")
                        print(f"   置信度: {data.get('confidence')}")
                    else:
                        print(f"❌ 单文本分析失败: {data.get('error')}")
                        all_passed = False
                else:
                    print(f"❌ 单文本分析请求失败: HTTP {response.status_code}")
                    all_passed = False
                    
            except Exception as e:
                print(f"❌ 单文本分析异常: {str(e)}")
                all_passed = False
        
        return all_passed
    
    def test_batch_analysis(self) -> bool:
        """测试批量文本情感分析"""
        test_texts = [
            "今天天气真好，我很开心！",
            "这个产品质量太差了，我很失望",
            "一般般吧，没什么特别的",
            "The customer service was excellent!",
            "Worst experience ever."
        ]
        
        try:
            payload = {"texts": test_texts}
            response = self.session.post(
                f"{self.base_url}/api/emotion-analysis/batch",
                json=payload,
                headers={"Content-Type": "application/json"}
            )
            
            if response.status_code == 200:
                data = response.json()
                results = data.get("results", [])
                
                print("✅ 批量分析成功")
                print(f"   分析文本数量: {len(results)}")
                
                for i, result in enumerate(results):
                    if result.get("success"):
                        print(f"   文本{i+1}: {result.get('emotion')} ({result.get('confidence')})")
                    else:
                        print(f"   文本{i+1}分析失败: {result.get('error')}")
                
                return len(results) == len(test_texts)
            else:
                print(f"❌ 批量分析失败: HTTP {response.status_code}")
                return False
                
        except Exception as e:
            print(f"❌ 批量分析异常: {str(e)}")
            return False
    
    def test_error_handling(self) -> bool:
        """测试错误处理"""
        test_cases = [
            {"text": ""},  # 空文本
            {"text": None},  # None值
            {},  # 缺少参数
            {"text": "a" * 10000},  # 超长文本
        ]
        
        all_passed = True
        for payload in test_cases:
            try:
                response = self.session.post(
                    f"{self.base_url}/api/emotion-analysis",
                    json=payload,
                    headers={"Content-Type": "application/json"}
                )
                
                if response.status_code == 200:
                    data = response.json()
                    if not data.get("success"):
                        print(f"✅ 错误处理正常: {data.get('error')}")
                    else:
                        print(f"⚠️  错误处理异常: 应该失败但未失败")
                else:
                    print(f"✅ 错误处理正常: HTTP {response.status_code}")
                    
            except Exception as e:
                print(f"❌ 错误处理异常: {str(e)}")
                all_passed = False
        
        return all_passed
    
    def test_performance(self) -> Dict[str, float]:
        """测试性能"""
        test_text = "这是一个用于性能测试的文本，包含一些情感词汇。"
        iterations = 5
        
        times = []
        for i in range(iterations):
            start_time = time.time()
            
            payload = {"text": test_text}
            response = self.session.post(
                f"{self.base_url}/api/emotion-analysis",
                json=payload,
                headers={"Content-Type": "application/json"}
            )
            
            end_time = time.time()
            times.append(end_time - start_time)
            
            if response.status_code != 200 or not response.json().get("success"):
                print(f"❌ 性能测试失败")
                return {}
        
        avg_time = sum(times) / len(times)
        min_time = min(times)
        max_time = max(times)
        
        print("✅ 性能测试完成")
        print(f"   平均响应时间: {avg_time:.2f}秒")
        print(f"   最快响应: {min_time:.2f}秒")
        print(f"   最慢响应: {max_time:.2f}秒")
        
        return {
            "average_time": avg_time,
            "min_time": min_time,
            "max_time": max_time
        }
    
    def run_all_tests(self) -> Dict[str, bool]:
        """运行所有测试"""
        print("🚀 开始情感分析服务测试...")
        print("=" * 50)
        
        results = {}
        
        # 1. 服务状态测试
        print("\n📋 1. 服务状态检查")
        results["service_status"] = self.test_service_status()
        
        # 2. 模型信息测试
        print("\n📋 2. 模型信息获取")
        results["model_info"] = self.test_model_info()
        
        # 3. 单文本分析测试
        print("\n📋 3. 单文本情感分析")
        results["single_analysis"] = self.test_single_analysis()
        
        # 4. 批量分析测试
        print("\n📋 4. 批量文本分析")
        results["batch_analysis"] = self.test_batch_analysis()
        
        # 5. 错误处理测试
        print("\n📋 5. 错误处理测试")
        results["error_handling"] = self.test_error_handling()
        
        # 6. 性能测试
        print("\n📋 6. 性能测试")
        perf_results = self.test_performance()
        results["performance"] = bool(perf_results)
        
        # 总结
        print("\n" + "=" * 50)
        print("📊 测试结果总结:")
        
        passed = sum(results.values())
        total = len(results)
        
        for test_name, passed_flag in results.items():
            status = "✅ 通过" if passed_flag else "❌ 失败"
            print(f"   {test_name}: {status}")
        
        print(f"\n🎯 总通过率: {passed}/{total} ({passed/total*100:.1f}%)")
        
        return results

def main():
    """主测试函数"""
    # 检查API密钥
    api_key = os.environ.get("HUGGINGFACEHUB_API_TOKEN")
    if not api_key:
        print("⚠️  警告: HUGGINGFACEHUB_API_TOKEN 环境变量未设置")
        print("   请在运行测试前设置环境变量:")
        print("   Windows: set HUGGINGFACEHUB_API_TOKEN=your_api_key_here")
        print("   Linux/Mac: export HUGGINGFACEHUB_API_TOKEN=your_api_key_here")
        return
    
    # 运行测试
    tester = EmotionAnalysisTester()
    results = tester.run_all_tests()
    
    # 保存测试结果
    try:
        with open("emotion_analysis_test_results.json", "w", encoding="utf-8") as f:
            json.dump(results, f, ensure_ascii=False, indent=2)
        print("\n💾 测试结果已保存到 emotion_analysis_test_results.json")
    except Exception as e:
        print(f"\n⚠️  保存测试结果失败: {str(e)}")

if __name__ == "__main__":
    main()