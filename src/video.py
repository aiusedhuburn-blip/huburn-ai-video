"""视频任务模型与生成流程（骨架实现）。"""
import uuid


def create_video_job(topic, ratio="9:16", style="cinematic"):
    """创建一个 AI 视频生成任务。"""
    return {
        "id": uuid.uuid4().hex[:12],
        "topic": topic,
        "ratio": ratio,
        "style": style,
        "status": "queued",
        "steps": ["script", "storyboard", "generate", "voice", "subtitles", "edit"],
    }


def build_storyboard(topic, scenes=5):
    """根据主题生成基础分镜清单。"""
    return [f"镜头 {i + 1}: 围绕「{topic}」展开" for i in range(scenes)]
