"""Provide formatting helpers shared by system monitoring scripts.

Users of the system utilities receive readable byte values instead of raw
counts, making command output easier to interpret during troubleshooting.
"""

def human_readable(number_of_bytes: int, round_int: int=0) -> str:
    match number_of_bytes:
        case n if n >= 1024 and n < 1024**2:
            return f"{round(n/(1024), round_int)} Kb"
        case n if n >= 1024**2 and n < 1024**3:
            return f"{round(n/(1024**2), round_int)} Mb"
        case n if n >= 1024**3:
            return f"{round(n/(1024**3), round_int)} Gb"
        case _:
            return f"{n}b"

    return ""
