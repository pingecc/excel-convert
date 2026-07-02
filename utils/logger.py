from __future__ import annotations

from datetime import datetime


class Logger:
    """控制台日志工具"""

    WIDTH = 62

    @classmethod
    def _time(cls) -> str:
        return datetime.now().strftime("%H:%M:%S")

    @classmethod
    def line(cls, char: str = "─") -> None:
        print(char * cls.WIDTH)

    @classmethod
    def title(cls, title: str) -> None:
        print()
        print("═" * cls.WIDTH)
        print(title.center(cls.WIDTH))
        print("═" * cls.WIDTH)

    @classmethod
    def section(cls, title: str) -> None:
        print()
        print("─" * cls.WIDTH)
        print(title)
        print("─" * cls.WIDTH)

    @classmethod
    def info(cls, message: str) -> None:
        print(f"[{cls._time()}] INFO     {message}")

    @classmethod
    def success(cls, message: str) -> None:
        print(f"[{cls._time()}] SUCCESS  {message}")

    @classmethod
    def warning(cls, message: str) -> None:
        print(f"[{cls._time()}] WARNING  {message}")

    @classmethod
    def error(cls, message: str) -> None:
        print(f"[{cls._time()}] ERROR    {message}")

    @classmethod
    def blank(cls) -> None:
        print()

    @classmethod
    def kv(cls, key: str, value: str) -> None:
        print(f"{key:<12}: {value}")

    @classmethod
    def wait(cls) -> None:
        input("\n按 Enter 键退出...")