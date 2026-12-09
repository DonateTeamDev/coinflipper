from .file import Flip
from . import file
def new_coin(name):
    new_obj = Flip(name=name)
    file.coin = new_obj
    return new_obj