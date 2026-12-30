import requests
import json
import random
from pathlib import Path
from typing import NamedTuple as nt
with open(Path(__file__).parent / "cats.json", "r", encoding="utf-8") as meow:
    data = json.load(meow)

class Response(nt):
    result: requests.Response
    cat : str

def _catlist():
    meowlist = list(data.keys())
    return meowlist

def _print_cat(status_code, printcat):
    code = str(status_code)
    shortcode = code[0]
    cat = data.get(shortcode, data["NO_CODE"])
    if data.get(code):
        cat = data[str(code)]
        if printcat:
            print(f"{cat} | {code}")
            return cat
        else: return cat
    elif data.get(code) == None:
        if printcat:
            print(f"{cat} | {code}")
        return cat
def request(
    method : str,
    url : str,
    printcat : bool = True,
    **kwargs
) -> Response:
    result = requests.request(method,url,**kwargs)
    code = result.status_code
    cat = _print_cat(code,printcat = printcat)
    return Response(result,cat)
def get(
    url : str,
    params = None,
    printcat : bool = True,
    **kwargs
) -> Response:
    result = request("GET", url, printcat=printcat, params=params, **kwargs)
    return result
def printthecat(code):
    cat = _print_cat(code,printcat=True)
    return cat
def getthecat(code):
    cat = _print_cat(code,printcat=False)
    return cat
def randomcat():
    meowlist = _catlist()
    number = random.choice(meowlist)
    cat = _print_cat(number,printcat=True)
    return cat
def allcats():
    meowlist = _catlist()
    for i in meowlist:
        _print_cat(i, printcat=True)
def duck():
    raise ImportError(
        "Wrong library.\n"
        "Oh you found this!\n"
        "Well, here we (mostly) have cats, if you want a project with a duck, check my other project.. cartons!\n"
        "https://www.github.com/AndPan3/cartons?utm_source=meowquest"
    )