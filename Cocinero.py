import threading
import time
import random
from datetime import datetime


class Cocinero(threading.Thread):
    """Clase que representa un cocinero como hilo de ejecución"""
    
    def __init__(self, nombre, lista_pedidos, lock_pedidos, lock_archivo):
        super().__init__()
        self.nombre = nombre
        self.lista_pedidos = lista_pedidos
        self.lock_pedidos = lock_pedidos
        self.lock_archivo = lock_archivo
    
    def run(self):
        """Método que ejecuta el hilo del cocinero"""
        while True:
            pedido = None
            
            with self.lock_pedidos:
                if not self.lista_pedidos:
                    break
                pedido = self.lista_pedidos.pop(0)
            
            print(f"{self.nombre} está preparando {pedido}")
            time.sleep(random.uniform(1, 3))
            print(f"{self.nombre} ha completado {pedido}")
            
            with self.lock_archivo:
                self.registrar_en_log(pedido)
        
        print(f"{self.nombre} ha terminado su turno.")
    
    def registrar_en_log(self, pedido):
        try:
            with open("log_pedidos.txt", "a", encoding="utf-8") as archivo:
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                archivo.write(f"{timestamp} - {self.nombre} completó {pedido}\n")
        except IOError as e:
            print(f"Error al escribir en el log: {e}")