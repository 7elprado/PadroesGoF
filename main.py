import sys
from pathlib import Path

from estrategias import PorMes, PorTipo
from observadores import MostrarNaTela, SalvarNoLog
from organizador import Organizador


def main():
    if len(sys.argv) < 2:
        print("Uso: python main.py <pasta> [--por tipo|mes]")
        sys.exit(1)

    pasta = Path(sys.argv[1]).expanduser()
    regra = PorMes() if "mes" in sys.argv else PorTipo()

    organizador = Organizador(regra)
    organizador.inscrever(MostrarNaTela())
    organizador.inscrever(SalvarNoLog(pasta / "historico.log"))

    print(f"Organizando {pasta}...")
    organizador.organizar(pasta)
    print("Pronto!")


if __name__ == "__main__":
    main()
