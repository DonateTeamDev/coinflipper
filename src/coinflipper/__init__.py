from .file import Flip
from . import file
from . import config
import importlib.metadata
def new_coin(name):
    new_obj = Flip(name=name)
    file.coin = new_obj
    return new_obj
def lang(language):
    if language in config.AVAILABLE_LANGS:
        config.CURRENT_LANG=language
        print(f"New language is {language}")
    else:
        print(f"{language} (maybe fake) isn't implemented in coinflipper.")
def version():
    try:
        return f"coinflipper {importlib.metadata.version('coinflipper')}"
    except importlib.metadata.PackageNotFoundError:
        return "coinflipper local, 0.2.0"