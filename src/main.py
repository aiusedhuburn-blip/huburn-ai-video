"""Huburn AI 视频工具命令行入口。"""
import argparse

from video import create_video_job


def main():
    parser = argparse.ArgumentParser(description="Huburn AI 视频工具")
    parser.add_argument("--topic", required=True, help="视频主题")
    parser.add_argument("--ratio", default="9:16", choices=["9:16", "16:9", "1:1"])
    parser.add_argument("--style", default="cinematic", help="画面风格")
    args = parser.parse_args()
    job = create_video_job(topic=args.topic, ratio=args.ratio, style=args.style)
    print(f"已创建视频任务: {job['id']} 主题={job['topic']} 画幅={job['ratio']}")


if __name__ == "__main__":
    main()
