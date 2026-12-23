"""字幕生成工具。"""


def format_timestamp(seconds):
    minutes, secs = divmod(int(seconds), 60)
    hours, minutes = divmod(minutes, 60)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},000"


def to_srt(lines, duration=3):
    """把文案行转换为 SRT 字幕文本。"""
    blocks = []
    for index, line in enumerate(lines):
        start = format_timestamp(index * duration)
        end = format_timestamp((index + 1) * duration)
        blocks.append(f"{index + 1}\n{start} --> {end}\n{line}\n")
    return "\n".join(blocks)
