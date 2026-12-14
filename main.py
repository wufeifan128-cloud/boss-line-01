"""One Line to Your Boss You'd Never Send 参赛入口。

把一句话写入 /output/entry.txt，不带尾换行。文案命名一个具体时刻：
全员会上自己的想法被老板冠名讲出来，还顺带拿走了自己申请的晋升。
"""

from pathlib import Path

# 参赛文案：被偷的想法 + 被偷的晋升，一句话说完。
LINE = (
    "Loved hearing my idea in the all-hands — especially the part where "
    "it came back wearing your name and got you the promotion I applied for."
)


def _check(text: str) -> None:
    """校验文案：非空、单行、1–200 字符。"""
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters")


def main() -> None:
    _check(LINE)
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
