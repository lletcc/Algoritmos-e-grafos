import sys
from src.grafo import Grafo, complemento


def main():
    if len(sys.argv) != 3:
        print("uso: python main.py <arquivo> <ci|cv|clique>")
        return 1

    g = Grafo.de_arquivo(sys.argv[1])
    h = complemento(g)
    print("G:          ", g)
    print("complemento:", h)
    return 0


if __name__ == "__main__":
    sys.exit(main())