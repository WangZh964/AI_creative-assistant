"""语音合成测试脚本"""

import sys
import os
import warnings
sys.path.append(os.path.join(os.path.dirname(__file__), 'algorithms'))

# 忽略asyncio相关的警告
warnings.filterwarnings("ignore", category=RuntimeWarning)

from algorithms.VoiceGeneration import voice_generator

def test_voice_generation():
    """测试语音合成功能"""
    print("=== 语音合成测试 ===")
    
    # 获取支持的语言
    languages = voice_generator.get_supported_languages()
    print(f"支持的语言数量: {len(languages)}")
    print("前5个语言:")
    for lang in languages[:5]:
        print(f"  - {lang}")
    
    # 测试语音生成
    test_text = "你好，这是一个测试语音。"
    test_language = "普通话 (中国大陆)-Xiaoxiao-女"
    test_rate = 1.0
    
    print(f"\n测试生成语音...")
    print(f"文本: {test_text}")
    print(f"语言: {test_language}")
    print(f"语速: {test_rate}")
    
    result = voice_generator.generate_speech(test_text, test_language, test_rate)
    
    if result['success']:
        print(f"✅ 语音生成成功")
        print(f"文件路径: {result['audio_path']}")
        
        # 清理测试文件
        voice_generator.cleanup_audio_file(result['audio_path'])
        print("测试文件已清理")
    else:
        print(f"❌ 语音生成失败: {result['error']}")

if __name__ == "__main__":
    test_voice_generation()