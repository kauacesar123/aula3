from lista_ligada import ListaLigada

class Fila:
  def __init__(self):
    self._elementos = ListaLigada()

  def Enfileirar(self, item):
    self.elementos.adicionar(item)

  def desendileirar(self):
    self._elementos.remover_inicio()

  def topo(self)
    id self.vazia():
      return None
    return self._elementos.primeiro.item

  def vazia(self):
    return self.elementos.vazia()

  def tamanho(self):
    return self.elementos.tamanho
