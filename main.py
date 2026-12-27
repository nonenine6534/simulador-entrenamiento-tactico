"""Simulador de entrenamiento táctico por equipos (educativo, datos ficticios)."""
from dataclasses import dataclass
import random

@dataclass
class Equipo:
    nombre: str
    energia: int = 100
    puntos: int = 0
    @property
    def energia_gastada(self): return 100 - self.energia
    @property
    def eficiencia(self):
        """Puntos por cada punto de energía gastada; 0 si aún no gastó."""
        return round(self.puntos / self.energia_gastada, 2) if self.energia_gastada else 0.0
    @property
    def nivel(self):
        if self.puntos >= 70: return "avanzado"
        if self.puntos >= 45: return "intermedio"
        return "inicial"
    def actuar(self, rng):
        avance = rng.randint(5, 20); gasto = rng.randint(3, 12)
        self.energia = max(0, self.energia - gasto)
        # Un equipo agotado rinde la mitad: modela fatiga, no solo azar.
        self.puntos += avance if self.energia > 0 else avance // 2
        return avance

def ranking(equipos):
    """Ordena por puntos y, en empate, por eficiencia (desempate justo)."""
    return sorted(equipos, key=lambda e: (e.puntos, e.eficiencia), reverse=True)

def simular(rondas=5, semilla=6716997, nombres=None):
    if rondas < 1: raise ValueError("rondas debe ser >= 1")
    rng = random.Random(semilla)
    equipos = [Equipo(n) for n in (nombres or ["Unidad Alfa","Unidad Bravo","Unidad Charlie","Unidad Delta"])]
    if not equipos: raise ValueError("se necesita al menos un equipo")
    for ronda in range(1, rondas + 1):
        for e in equipos: e.actuar(rng)
        print(f"Ronda {ronda}: " + ", ".join(f"{e.nombre}={e.puntos}pts/{e.energia}%" for e in equipos))
    print("\nRanking final (puntos, nivel, eficiencia):")
    for i, e in enumerate(ranking(equipos), 1):
        print(f"{i}. {e.nombre}: {e.puntos} pts, nivel {e.nivel}, eficiencia {e.eficiencia}")
    return equipos

if __name__ == "__main__":
    simular()
