from abc import ABC, abstractmethod

class Empleado(ABC):
    def __init__(self, id_empleado: int, nombre: str, salario_base: float = 0):
        self.id_empleado = id_empleado
        self.nombre = nombre
        self.salario_base = salario_base

    @abstractmethod
    def calcular_salario(self):
        pass

    @abstractmethod
    def obtener_rol(self):
        pass

    def __str__(self):
        return f"[{self.id_empleado}] {self.nombre} | Rol: {self.obtener_rol()} | Salario: {self.calcular_salario()}"

    def __gt__(self, otro: Empleado):
        return self.calcular_salario() > otro.calcular_salario()


class EmpleadoTiempoCompleto(Empleado):
    def __init__(self, id_empleado: int, nombre: str, salario_base: float, bono_fijo: float = 100):
        super().__init__(id_empleado, nombre, salario_base)
        self.bono_fijo = bono_fijo
         
    def calcular_salario(self)->float:
        return self.salario_base + self.bono_fijo

    def obtener_rol(self) -> str:
        return "Tiempo Completo"

class EmpleadoTiempoParcial(Empleado):
    def __init__(self, id_empleado: int, nombre: str, horas: int, salario_hora: float):
        super().__init__(id_empleado, nombre)
        self.horas = horas
        self.salario_hora = salario_hora

    def calcular_salario(self) -> float:
        return self.horas * self.salario_hora

    def obtener_rol(self) -> str:
        return "Tiempo Parcial"

class Gerente(Empleado):
    def __init__(self, id_empleado: int, nombre: str, salario_base: float, empleados_a_cargo: int = 0, comision_por_empleado: float = 0.0):
        super().__init__(id_empleado, nombre, salario_base)
        self.empleados_a_cargo = empleados_a_cargo
        self.comision_por_empleado = comision_por_empleado

    def calcular_salario(self) -> float:
        return self.salario_base + (self.empleados_a_cargo * self.comision_por_empleado)

    def obtener_rol(self) -> str:
        return "Gerente"

empleado1 = EmpleadoTiempoCompleto(1, "Pikachu", 1000.0, 200.0)
empleado2 = EmpleadoTiempoParcial(2, "Charizard", 40, 7.5)
empleado3 = Gerente(3, "Bulbasaur", 1500.0, 10, 50.0)

print(empleado1)
print(empleado2)
print(empleado3)

print(empleado1.calcular_salario())
print(empleado2.calcular_salario())
print(empleado3.calcular_salario())