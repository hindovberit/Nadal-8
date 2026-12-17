import random


def calculate_hit(name, weapon):
    """Arvutab löögijõu tegelase nime ja relva nime pikkuse põhjal.

    Args:
        name (str): Tegelase nimi.
        weapon (str): Relva nimi.

    Returns:
        int: Löögijõu arvuline väärtus.
    """
    baas = len(name)
    boonus = random.randint(0, len(weapon))

    return baas + boonus
