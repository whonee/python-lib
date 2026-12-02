import eggsample


@eggsample.hookimpl
def eggsample_add_ingredients() -> list:
    print("Debug: eggsample add ingredients ...")
    spices = ["salt", "pepper"]
    eggs = ["egg", "egg"]
    return spices + eggs


@eggsample.hookimpl
def eggsample_prep_condiments(condiments: dict) -> None:
    print("Debug: eggsample prepare condiments ...")
    condiments["mint sauce"] = 1
