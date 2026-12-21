"""Marcação experimental de percussão no violão em 2/4, v0.1.0."""
def contatos(compassos, bpm, inicio=0):
    """Retorna o instante em segundos do segundo pulso de cada compasso."""
    if bpm <= 0 or compassos < 0:
        raise ValueError("Confira andamento e número de compassos")
    return [inicio+(2*i+1)*60/bpm for i in range(compassos)]

def arco(fase, altura=32):
    """Deslocamento vertical entre dois ataques, positivo para cima."""
    p=max(0,min(1,fase))
    return 4*altura*p*(1-p)
