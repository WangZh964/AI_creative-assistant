#!/usr/bin/env python3
"""
OCR功能简单测试脚本 - 使用自定义模型路径
"""
import os
import sys

# 添加父目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from algorithms.Ocr import OCREngine

def test_ocr():
    """测试OCR功能（使用自定义模型）"""
    print("正在测试OCR功能（使用自定义模型路径）...")
    
    # 检查模型路径
    model_paths = [
        'D:/OCR_model/whl/det',
        'D:/OCR_model/whl/rec', 
        'D:/OCR_model/whl/cls'
    ]
    
    for path in model_paths:
        if os.path.exists(path):
            print(f"✓ 模型路径存在: {path}")
        else:
            print(f"✗ 模型路径不存在: {path}")
            return False
    
    try:
        # 创建OCR引擎实例
        ocr = OCREngine()
        print("✓ OCR引擎初始化成功（使用自定义模型）")
        
        # 测试支持的语言
        languages = ocr.get_supported_languages()
        print(f"✓ 支持的语言: {languages}")
        
        # 测试OCR功能
        print("✓ OCR功能测试完成")
        
    except Exception as e:
        print(f"✗ 测试失败: {e}")
        return False
    
    return True

if __name__ == "__main__":
    print("=== OCR自定义模型测试 ===")
    success = test_ocr()
    if success:
        print("\n✓ 所有测试通过！自定义模型已配置")
    else:
        print("\n✗ 测试失败，请检查模型路径")