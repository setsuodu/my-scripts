# bilibili 收藏夹视频json下载查缺

import os
import json

# 定义要检查的视频格式后缀
VIDEO_EXTENSIONS = ('.mp4', '.mkv', '.flv', '.avi', '.mov')

def scan_missing_videos():
    # 1. 自动定位当前脚本所在的目录
    current_dir = os.path.dirname(os.path.abspath(__file__))
    json_path = os.path.join(current_dir, 'video_list.json')
    
    # 2. 检查 JSON 文件是否存在
    if not os.path.exists(json_path):
        print(f"❌ 未在当前目录找到 'video_list.json' 文件，请检查文件名是否正确！")
        return

    # 3. 读取 JSON 数据
    with open(json_path, 'r', encoding='utf-8') as f:
        try:
            json_data = json.load(f)
        except Exception as e:
            print(f"❌ JSON 文件解析失败，请检查格式。错误信息: {e}")
            return

    # 4. 获取当前目录下所有的视频文件
    all_files = os.listdir(current_dir)
    video_files = [f for f in all_files if f.lower().endswith(VIDEO_EXTENSIONS)]
    
    missing_items = []
    
    # 5. 开始比对扫描
    for item in json_data:
        bvid = item.get('bvid')
        suggested_name = item.get('suggestedFilename') or item.get('suggested_filename')
        
        # 检查现有的视频文件名中，是否包含该视频的 bvid 或建议文件名
        found = False
        for video_name in video_files:
            if (bvid and bvid in video_name) or (suggested_name and suggested_name in video_name):
                found = True
                break
                
        if not found:
            missing_items.append(item)
            
    # 6. 打印输出结果
    print(f"==================================================")
    print(f"📊 扫描报告（当前目录）：")
    print(f"   - JSON 中总计配置: {len(json_data)} 个视频")
    print(f"   - 文件夹内实际识别: {len(video_files)} 个视频文件")
    print(f"   - 最终确认缺失: {len(missing_items)} 个视频")
    print(f"==================================================")
    
    if missing_items:
        print("\n❌ 缺失的视频列表如下：")
        for idx, item in enumerate(missing_items, 1):
            print(f"【{idx}】 UP主: {item['author']} | BV号: {item['bvid']}")
            print(f"     标题: {item['title']}\n")
    else:
        print("\n✅ 恭喜！同级目录下的视频文件与 JSON 配置完美吻合，没有缺失！")

if __name__ == '__main__':
    scan_missing_videos()
