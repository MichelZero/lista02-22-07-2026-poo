# autor: Michel
# data: 22/07/2026

class Lampada:
    def __init__(self, cor: str, voltagem: int):
        self._cor = cor
        self._voltagem = voltagem
        self._ligada = False

    def ligar(self):
        self._ligada = True

    def desligar(self):
        self._ligada = False

    # Método para verificar se a lâmpada está ligada
    # Verificação do estado da lâmpada
    # usei opcional o "->" bool para indicar que o método retorna um valor booleano
    def esta_ligada(self) -> bool:
        return self._ligada
      
    def exibir_status(self):
        status = "ligada" if self._ligada else "desligada"
        print(f"Lâmpada {self._cor}, {self._voltagem}V, está {status}.")


# Teste do objeto
if __name__ == "__main__":
    print("Teste do objeto Lampada")
    minha_lampada = Lampada("Branca", 110)
    minha_lampada.ligar()
    minha_lampada.exibir_status()