import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from algorithms.MusicGeneration import music_generator

def test_replicate_music():
    """测试Replicate音乐生成"""
    print("🎵 测试Replicate API音乐生成")
    print("=" * 50)
    
    try:
        # 测试获取参数
        print("1. 获取支持的参数...")
        params = music_generator.get_supported_params()
        print("支持的参数:", params)
        print()
        
        # 测试单个音乐生成
        print("2. 测试单个音乐生成...")
        descriptions = ["欢快的电子音乐，适合派对场景"]
        result = music_generator.generate_music(descriptions, duration=5.0)
        
        if result['success']:
            print("✅ 音乐生成成功!")
            print(f"生成文件数: {len(result['generated_files'])}")
            for file_info in result['generated_files']:
                print(f"文件: {file_info['filename']}")
                print(f"路径: {file_info['filepath']}")
                print(f"大小: {file_info['file_size']} bytes")
        else:
            print("❌ 生成失败:", result['error'])
        
        print()
        
        # 测试批量生成
        print("3. 测试批量音乐生成...")
        descriptions = [
            "舒缓的钢琴曲，适合冥想",
            "动感的摇滚音乐，充满活力",
            "轻松的爵士乐，适合咖啡厅"
        ]
        result = music_generator.generate_music(descriptions, duration=3.0)
        
        if result['success']:
            print("✅ 批量生成成功!")
            print(f"生成文件数: {len(result['generated_files'])}")
            for file_info in result['generated_files']:
                print(f"- {file_info['filename']} ({file_info['description'][:20]}...)")
        else:
            print("❌ 批量生成失败:", result['error'])
            
    except Exception as e:
        print(f"❌ 测试失败: {e}")

if __name__ == "__main__":
    test_replicate_music()