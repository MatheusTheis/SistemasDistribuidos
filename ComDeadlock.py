import threading, time

class Mesa:
    def __init__(self, n):
        self.n = n
        self.garfos = [threading.Lock() for _ in range(n)]
    def pegar_garfos(self, i):
        esq, dir = i, (i + 1) % self.n
        self.garfos[esq].acquire()
        print(f"Filosofo {i} pegou o garfo esquerdo {esq}.")
        self.garfos[dir].acquire()  # sem timeout
        print(f"Filosofo {i} pegou o garfo direito {dir}.")
    def devolver_garfos(self, i):
        esq, dir = i, (i + 1) % self.n
        self.garfos[dir].release(); self.garfos[esq].release()

class Filosofo(threading.Thread):
    def __init__(self, i, mesa, barrier):
        super().__init__(); self.i=i; self.mesa=mesa; self.barrier=barrier
    def run(self):
        self.barrier.wait()          # sincroniza largada (aumenta a chance)
        self.mesa.pegar_garfos(self.i)
        print(f"Filosofo {self.i} está comendo...")
        time.sleep(0.5)
        self.mesa.devolver_garfos(self.i)

if __name__ == "__main__":
    N=5; mesa=Mesa(N); b=threading.Barrier(N)
    fs=[Filosofo(i, mesa, b) for i in range(N)]
    [f.start() for f in fs]
    [f.join() for f in fs]  # tende a travar aqui (deadlock)