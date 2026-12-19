import os
import sys


def get_folder_size(path):
    total = 0
    try:
        for entry in os.scandir(path):
            if entry.is_file(follow_symlinks=False):
                total += entry.stat().st_size
            elif entry.is_dir(follow_symlinks=False):
                total += get_folder_size(entry.path)
    except (PermissionError, FileNotFoundError):
        pass
    return total


def format_size(size_bytes):
    for unit in ["B", "KB", "MB", "GB", "TB"]:
        if size_bytes < 1024:
            return f"{size_bytes:.2f} {unit}"
        size_bytes /= 1024
    return f"{size_bytes:.2f} PB"


def format_bar(ratio, width=24):
    ratio = max(0.0, min(1.0, ratio))
    filled = round(ratio * width)
    empty = width - filled
    pct = int(round(ratio * 100))

    top_bottom = "+" + ("-" * (width + 2)) + "+"
    middle = f"| {'#' * filled}{'*' * empty} |  {pct}%"
    return top_bottom, middle, top_bottom


def main():
    target = sys.argv[1] if len(sys.argv) > 1 else "."
    if not os.path.isdir(target):
        print("Caminho inválido.")
        return

    sizes = []
    try:
        for entry in os.scandir(target):
            if entry.is_dir(follow_symlinks=False):
                sizes.append((entry.name, get_folder_size(entry.path)))
    except PermissionError:
        print("Sem permissão para ler esta pasta.")
        return

    sizes.sort(key=lambda x: x[1], reverse=True)
    total_size = sum(size for _, size in sizes)

    print(f"\nTamanho das pastas em: {os.path.abspath(target)}\n")
    if not sizes:
        print("Não existem subpastas aqui.")
        return

    for name, size in sizes:
        ratio = (size / total_size) if total_size > 0 else 0.0
        top, mid, bot = format_bar(ratio, width=22)
        print(f"{name} ({format_size(size)})")
        print(f" {top}")
        print(f"  {mid}")
        print(f" {bot}\n")


if __name__ == "__main__":
    main()
