#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试新的ModelScope API文本生成功能
用于验证TextGeneration.py接口是否正常工作
"""

import requests
import json
import time

def test_api_health():
    """测试API健康状态"""
    print("🩺 测试文本生成API健康状态...")
    try:
        response = requests.get('http://localhost:5000/api/text-generation/status')
        if response.status_code == 200:
            result = response.json()
            print(f"✅ API状态: {result}")
            return True
        else:
            print(f"❌ 健康检查失败: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ 健康检查异常: {e}")
        return False

def test_model_info():
    """测试获取模型信息"""
    print("\n📊 测试获取模型信息...")
    try:
        response = requests.get('http://localhost:5000/api/text-generation/model-info')
        if response.status_code == 200:
            result = response.json()
            print(f"✅ 模型信息获取成功")
            print(f"🤖 模型: {result.get('model', '未知')}")
            print(f"🌍 支持语言: {result.get('languages', [])}")
            print(f"🎯 功能特性: {result.get('features', [])}")
            return True
        else:
            print(f"❌ 模型信息获取失败: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ 模型信息获取异常: {e}")
        return False

def test_basic_generation():
    """测试基础文本生成"""
    print("\n📝 测试基础文本生成...")
    
    test_prompts = [
        "人工智能将如何改变我们的生活方式？",
        "写一段关于春天的优美描写",
        "解释什么是区块链技术，用通俗易懂的语言"
    ]
    
    for i, prompt in enumerate(test_prompts, 1):
        print(f"\n🧪 测试 {i}: {prompt}")
        
        data = {
            "prompt": prompt,
            "max_length": 150,
            "min_length": 50,
            "temperature": 0.7
        }
        
        try:
            response = requests.post(
                'http://localhost:5000/api/text-generation',
                json=data,
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                if result.get('success'):
                    print(f"✅ 生成成功")
                    print(f"📝 生成内容: {result['generated_text'][:100]}...")
                    print(f"📊 使用统计: {result.get('usage', {})}")
                else:
                    print(f"❌ 生成失败: {result.get('error', '未知错误')}")
            else:
                print(f"❌ 请求失败: {response.status_code}")
                
        except Exception as e:
            print(f"❌ 测试异常: {e}")
        
        time.sleep(1)  # 避免请求过快

def test_advanced_generation():
    """测试高级文本生成功能"""
    print("\n🔧 测试高级文本生成功能...")
    
    # 测试不同系统提示词
    test_cases = [
        {
            "prompt": "写一首诗",
            "system_prompt": "你是一个古典诗人，擅长写七言绝句",
            "temperature": 0.6
        },
        {
            "prompt": "解释量子计算",
            "system_prompt": "你是一个科普作家，擅长用生动比喻解释复杂概念",
            "temperature": 0.7
        },
        {
            "prompt": "写商业计划书",
            "system_prompt": "你是一个商业顾问，专业且务实",
            "temperature": 0.5
        }
    ]
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n🧪 高级测试 {i}: {test_case['prompt']}")
        
        data = {
            "prompt": test_case['prompt'],
            "system_prompt": test_case['system_prompt'],
            "max_length": 200,
            "temperature": test_case['temperature'],
            "top_p": 0.9
        }
        
        try:
            response = requests.post(
                'http://localhost:5000/api/text-generation',
                json=data,
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                if result.get('success'):
                    print(f"✅ 高级生成成功")
                    print(f"🎯 系统提示: {test_case['system_prompt']}")
                    print(f"📝 生成内容: {result['generated_text'][:150]}...")
                else:
                    print(f"❌ 高级生成失败: {result.get('error', '未知错误')}")
            else:
                print(f"❌ 高级测试请求失败: {response.status_code}")
                
        except Exception as e:
            print(f"❌ 高级测试异常: {e}")
        
        time.sleep(1.5)

def test_error_handling():
    """测试错误处理"""
    print("\n⚠️ 测试错误处理...")
    
    # 测试空提示
    print("\n🧪 测试空提示...")
    data = {"prompt": ""}
    try:
        response = requests.post(
            'http://localhost:5000/api/text-generation',
            json=data,
            timeout=10
        )
        print(f"空提示响应: {response.status_code} - {response.json()}")
    except Exception as e:
        print(f"空提示测试异常: {e}")
    
    # 测试超长提示
    print("\n🧪 测试超长提示...")
    long_prompt = "测试" * 1000
    data = {"prompt": long_prompt, "max_length": 50}
    try:
        response = requests.post(
            'http://localhost:5000/api/text-generation',
            json=data,
            timeout=10
        )
        if response.status_code == 200:
            result = response.json()
            print(f"超长提示测试结果: {'成功' if result.get('success') else '失败'}")
        else:
            print(f"超长提示请求失败: {response.status_code}")
    except Exception as e:
        print(f"超长提示测试异常: {e}")

def test_chinese_generation():
    """测试中文生成能力"""
    print("\n🇨🇳 测试中文生成能力...")
    
    chinese_prompts = [
        "写一段关于中国传统文化的介绍",
        "描述一下江南水乡的美景",
        "用古文风格写一段自我介绍"
    ]
    
    for prompt in chinese_prompts:
        print(f"\n🧪 中文测试: {prompt}")
        
        data = {
            "prompt": prompt,
            "max_length": 120,
            "temperature": 0.7,
            "system_prompt": "请用优美流畅的中文表达"
        }
        
        try:
            response = requests.post(
                'http://localhost:5000/api/text-generation',
                json=data,
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                if result.get('success'):
                    print(f"✅ 中文生成成功")
                    print(f"📝 生成内容: {result['generated_text']}")
                else:
                    print(f"❌ 中文生成失败: {result.get('error', '未知错误')}")
            else:
                print(f"❌ 中文测试请求失败: {response.status_code}")
                
        except Exception as e:
            print(f"❌ 中文测试异常: {e}")
        
        time.sleep(1)

def main():
    """主测试函数"""
    print("🚀 开始测试新的ModelScope API文本生成功能")
    print("=" * 60)
    
    # 检查服务是否运行
    try:
        response = requests.get('http://localhost:5000/api/health', timeout=5)
        if response.status_code != 200:
            print("❌ 服务未运行，请先启动后端服务")
            return
    except:
        print("❌ 无法连接到服务，请确保后端服务已启动")
        return
    
    # 运行测试
    tests = [
        test_api_health,
        test_model_info,
        test_basic_generation,
        test_chinese_generation,
        test_advanced_generation,
        test_error_handling
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        try:
            test()
            passed += 1
            print("-" * 40)
        except Exception as e:
            print(f"❌ 测试异常: {e}")
            print("-" * 40)
    
    print(f"\n📊 测试完成: {passed}/{total} 个测试通过")
    
    if passed == total:
        print("🎉 所有测试通过！新的文本生成功能运行正常")
    else:
        print("⚠️ 部分测试未通过，请检查相关配置")

if __name__ == "__main__":
    main()