#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试AI视频生成功能
使用Hugging Face API生成高质量AI视频
"""

import requests
import json
import os
import time

# 基础配置
BASE_URL = "http://localhost:5000"

class AIVideoTester:
    def __init__(self):
        self.base_url = BASE_URL
        
    def test_health_check(self):
        """测试服务健康检查"""
        print("🩺 测试服务健康检查...")
        try:
            response = requests.get(f"{self.base_url}/health")
            result = response.json()
            print(f"健康状态: {'✅ 正常' if result.get('status') == 'healthy' else '❌ 异常'}")
            return result.get('status') == 'healthy'
        except Exception as e:
            print(f"❌ 健康检查失败: {e}")
            return False
    
    def test_text_to_video(self, text_prompt):
        """测试文字转视频功能"""
        print(f"\n🎬 测试文字转视频: {text_prompt[:50]}...")
        
        payload = {
            "text": text_prompt
        }
        
        try:
            response = requests.post(
                f"{self.base_url}/api/video/text-to-video",
                json=payload,
                headers={'Content-Type': 'application/json'}
            )
            
            result = response.json()
            
            if result.get('success'):
                print("✅ AI视频生成成功!")
                print(f"📁 文件路径: {result.get('filepath')}")
                print(f"📊 文件大小: {result.get('file_size')} bytes")
                print(f"🤖 使用模型: {result.get('model')}")
                return result
            else:
                print(f"❌ 生成失败: {result.get('error')}")
                return None
                
        except Exception as e:
            print(f"❌ 请求失败: {e}")
            return None
    
    def test_multiple_prompts(self):
        """测试多个不同的提示词"""
        test_prompts = [
            "一只可爱的小猫在花园里追逐蝴蝶",
            "夕阳下的海边，海浪轻轻拍打着沙滩",
            "未来科技城市，飞行汽车在空中穿梭",
            "雪山顶上的日出，金色阳光洒在白雪上",
            "森林里的小鹿在溪流边喝水"
        ]
        
        results = []
        for i, prompt in enumerate(test_prompts, 1):
            print(f"\n{'='*50}")
            print(f"测试 {i}/{len(test_prompts)}: {prompt}")
            
            result = self.test_text_to_video(prompt)
            if result:
                results.append(result)
            
            # 等待一下避免API限制
            if i < len(test_prompts):
                time.sleep(5)
        
        return results
    
    def test_error_handling(self):
        """测试错误处理"""
        print("\n🧪 测试错误处理...")
        
        # 测试空文本
        print("测试空文本...")
        result = self.test_text_to_video("")
        
        # 测试超长文本
        long_text = "这是一个超长的测试文本" * 100
        print("测试超长文本...")
        result = self.test_text_to_video(long_text)
        
        # 测试特殊字符
        special_text = "测试特殊字符: !@#$%^&*()_+{}[]|\\:;\"'<>?,./"
        print("测试特殊字符...")
        result = self.test_text_to_video(special_text)
    
    def run_all_tests(self):
        """运行所有测试"""
        print("🚀 开始AI视频生成测试...")
        print("=" * 60)
        
        # 检查服务
        if not self.test_health_check():
            print("❌ 服务未启动，请先启动后端服务")
            return
        
        # 检查API密钥
        hf_token = os.environ.get("HUGGINGFACEHUB_API_TOKEN")
        if not hf_token:
            print("⚠️  未设置HUGGINGFACEHUB_API_TOKEN环境变量")
            print("   请设置: set HUGGINGFACEHUB_API_TOKEN=your_token_here")
            return
        
        print("✅ Hugging Face API Token已配置")
        
        # 运行测试
        results = self.test_multiple_prompts()
        
        # 测试错误处理
        self.test_error_handling()
        
        # 总结
        print("\n" + "=" * 60)
        print(f"📊 测试结果总结:")
        print(f"   成功生成: {len(results)} 个视频")
        if results:
            print(f"   平均文件大小: {sum(r.get('file_size', 0) for r in results)//len(results)} bytes")
        print("✅ AI视频生成测试完成!")

if __name__ == "__main__":
    tester = AIVideoTester()
    tester.run_all_tests()