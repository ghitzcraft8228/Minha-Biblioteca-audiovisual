"""Posições em afinação padrão • 0.1.0 • experimental.

Python 3.10+, sem dependências. Os exemplos também são testes:
python -m doctest posicoes.py

>>> posicoes([38, 57], casa_maxima=5)
((4, 0, 1), (3, 2, 0))
>>> posicoes([50], ocupadas=(4,), casa_maxima=5)
((5, 5, 0),)
>>> posicoes([40, 40], casa_maxima=5)
Traceback (most recent call last):
...
ValueError: min() iterable argument is empty

A entrada descreve um ataque. O chamador controla a duração e as cordas
ocupadas. Se não houver combinação, revisar a sustentação ou a posição.
O marcador de oitava permite distinguir a nota adaptada do áudio.
"""
from itertools import product

AFINACAO = (40, 45, 50, 55, 59, 64)

def posicoes(notas, ocupadas=(), casa_maxima=12):
    """Devolve (corda, casa, oitavas acima) em ordem de entrada.

    Mantém cordas ocupadas livres de novos ataques. Sobe os graves
    fora da extensão pelo menor número possível de oitavas.
    """
    candidatos = []
    for nota in notas:
        if not isinstance(nota, int) or not 0 <= nota <= 127:
            raise ValueError("Nota MIDI inválida")
        oitavas = max(0, (40 - nota + 11) // 12)
        altura = nota + 12 * oitavas
        candidatos.append([(6-i, altura-solta, oitavas)
                           for i, solta in enumerate(AFINACAO)
                           if 0 <= altura-solta <= casa_maxima and 6-i not in ocupadas])
    def custo(grupo):
        casas = [c for _, c, _ in grupo if c]
        return (max(casas, default=0), sum(casas))
    validos = (g for g in product(*candidatos)
               if len({c for c, _, _ in g}) == len(g))
    return min(validos, key=custo)
