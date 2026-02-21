import inspect

from robotlibcore import keyword


def robot_keyword(tags: list[str]):

    def deco(cls):
        for func_name, func in inspect.getmembers_static(cls, inspect.isfunction):
            if not func_name.startswith("_") and not func.__module__.startswith(
                "robotlibcore"
            ):
                name = inspect.getattr_static(func, "robot_name", None)
                types = inspect.getattr_static(func, "robot_types", ())
                if keyword_tags := inspect.getattr_static(func, "robot_tags", ()):
                    tags.extend(keyword_tags)
                keyword(name=name, tags=tags, types=types)(func)
        return cls

    return deco
