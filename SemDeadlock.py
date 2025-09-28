import threading
import time
import random

class Mesa:
    def __init__(self, n):
        self.n = n
        self.garfos = [threading.Semaphore(1) for _ in range(n)]

    def pegar_garfos(self, i):
        esquerda = i
        direita = (i + 1) % self.n
        # ordem alternada para evitar deadlock
        primeiro, segundo = (esquerda, direita) if i % 2 == 0 else (direita, esquerda)

        self.garfos[primeiro].acquire()
        self.garfos[segundo].acquire()
        print(f"Filosofo {i} pegou os garfos {primeiro} e {segundo}.")

    def devolver_garfos(self, i):
        esquerda = i
        direita = (i + 1) % self.n
        self.garfos[esquerda].release()
        self.garfos[direita].release()
        print(f"Filosofo {i} devolveu os garfos {esquerda} e {direita}.")


class Filosofo(threading.Thread):
    TEMPO_MAXIMO = 2
    CICLOS = 2

    def __init__(self, id, mesa):
        super().__init__()
        self.id = id
        self.mesa = mesa

    def pensar(self):
        print(f"Filosofo {self.id} está pensando...")
        time.sleep(random.uniform(0, self.TEMPO_MAXIMO))

    def comer(self):
        print(f"Filosofo {self.id} está comendo...")
        time.sleep(random.uniform(0, self.TEMPO_MAXIMO))

    def run(self):
        for _ in range(self.CICLOS):
            self.pensar()
            self.mesa.pegar_garfos(self.id)
            try:
                self.comer()
            finally:
                self.mesa.devolver_garfos(self.id)
        print(f"Filosofo {self.id} terminou seus ciclos.")


class Main:
    @staticmethod
    def start():
        N = 5
        mesa = Mesa(N)
        filosofos = [Filosofo(i, mesa) for i in range(N)]

        for f in filosofos:
            f.start()
        for f in filosofos:
            f.join()


if __name__ == "__main__":
    Main.start()