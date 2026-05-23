def deep_keys(d: dict) -> list[str]:
    if not isinstance(d, dict):
        raise TypeError(f"Expected dict, got {type(d).__name__}")

    result: list[str] = []
    seen: set[int] = set()

    def walk(current: dict, path: list[str]) -> None:
        obj_id = id(current)
        if obj_id in seen:
            return
        seen.add(obj_id)

        for key in sorted(current):
            value = current[key]
            new_path = path + [key]
            if isinstance(value, dict):
                walk(value, new_path)
            else:
                result.append(".".join(new_path))

    walk(d, [])
    return result