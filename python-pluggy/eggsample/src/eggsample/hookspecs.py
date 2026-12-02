import pluggy

hookspec = pluggy.HookspecMarker("eggsample")


@hookspec
def eggsample_add_ingredients(ingredients: list):
    """Have a look at the ingredients, and you can offer yout own.

    Args:
        ingredients (list): the ingredients, don't chage them easily!

    Returns:
        a list of ingredients.
    """


@hookspec
def eggsample_prep_condiments(condiments: dict):
    """Reorgnize the condiments tray to your heart's content.

    Args:
        condiments (dict): some sauces and stuff

    Return:
        ...
    """
