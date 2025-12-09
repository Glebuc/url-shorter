from string import digits, ascii_letters
from secrets import choice

ALL_SYMBOLS: str = ascii_letters + digits

def generate_random_slug(size_slug: int = 6):
    slug = ""
    for _ in range(size_slug):
        slug += choice(ALL_SYMBOLS)
    return slug