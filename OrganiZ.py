from pathlib import Path
import shutil
import datetime

origin = Path(".")
SELF_SCRIPT = Path(__file__).resolve() if "__file__" in globals() else None

def is_safe(ele: Path) -> bool:
    return False if (SELF_SCRIPT and ele.resolve() == SELF_SCRIPT) or ele.name.startswith("OrganiZ_") else True
SIZE=["Bytes","KB","MB","GB"]
FILES = [ele for ele in origin.iterdir() if ele.is_file() and is_safe(ele)]
FOLDERS = [ele for ele in origin.iterdir() if ele.is_dir() and is_safe(ele)]
EXTENSIONS = sorted(set([ele.suffix.strip(".") for ele in FILES if ele.suffix]))
OrganizPath=Path(origin / f"OrganiZ_{datetime.date.today():%Y-%m-%d}")

def genDict(origin):
    return {ex: origin / ex for ex in EXTENSIONS}
def Size(ele: Path):
    ele.
    pass

def Organiz():
    OrganizPath.mkdir(parents=True, exist_ok=True)
    for ex in genDict(OrganizPath).keys():
        (OrganizPath/ex).mkdir(parents=True, exist_ok=True)
    for fil in FILES:
        ext = fil.suffix.strip(".")
        order=genDict(OrganizPath)[ext]
        shutil.move(fil, order)

def Tree(dir_path: Path, prefijo: str = ""):
    contenidos = sorted(list(dir_path.iterdir()), key=lambda p: (p.is_file(), p.name.lower()))
    total = len(contenidos)
    for i, elemento in enumerate(contenidos):
        isLast = (i == total - 1)
        conector = "└── " if isLast else "├── "
        icono = "📁 " if elemento.is_dir() else "📄 "
        print(f"{prefijo}{conector}{icono}{elemento.name}{Size(elemento)}")
        if elemento.is_dir():
            extension_prefijo = "    " if isLast else "│   "
            Tree(elemento, prefijo + extension_prefijo)

print(f"📁 {OrganizPath.resolve().name} ({Size(OrganizPath)})")
Tree(OrganizPath)
Organiz()