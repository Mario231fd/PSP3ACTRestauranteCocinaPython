import threading
from Pedido import Pedido      # ⬅️ ESTO ES CRUCIAL
from Cocinero import Cocinero  # ⬅️ ESTO ES CRUCIAL


class Cocina:
    def __init__(self):
        self.lista_pedidos = [
            Pedido(1, "Pizza Margarita"),
            Pedido(2, "Pasta Carbonara"),
            Pedido(3, "Ensalada César"),
            Pedido(4, "Hamburguesa Completa"),
            Pedido(5, "Sushi Variado"),
            Pedido(6, "Paella Valenciana"),
            Pedido(7, "Lasaña Boloñesa"),
            Pedido(8, "Tacos Mexicanos")
        ]
        
        self.lock_pedidos = threading.Lock()
        self.lock_archivo = threading.Lock()
        self.cocineros = []
    
    def inicializar_log(self):
        try:
            with open("log_pedidos.txt", "w", encoding="utf-8") as archivo:
                archivo.write("=== LOG DE PEDIDOS ===\n")
        except IOError as e:
            print(f"Error al inicializar el log: {e}")
    
    def iniciar_simulacion(self):
        print("=== SIMULACIÓN DE COCINA CONCURRENTE ===\n")
        print(f"Total de pedidos a procesar: {len(self.lista_pedidos)}\n")
        
        self.inicializar_log()
        
        self.cocineros = [
            Cocinero("Cocinero 1", self.lista_pedidos, self.lock_pedidos, self.lock_archivo),
            Cocinero("Cocinero 2", self.lista_pedidos, self.lock_pedidos, self.lock_archivo),
            Cocinero("Cocinero 3", self.lista_pedidos, self.lock_pedidos, self.lock_archivo)
        ]
        
        for cocinero in self.cocineros:
            cocinero.start()
        
        for cocinero in self.cocineros:
            cocinero.join()
        
        print("\n=== Todos los pedidos han sido procesados ===")


def main():
    cocina = Cocina()
    cocina.iniciar_simulacion()


if __name__ == "__main__":
    main()