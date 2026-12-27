# Simulador de entrenamiento táctico

Simula ejercicios de entrenamiento por equipos con puntuación, energía, niveles y ranking. Proyecto educativo de práctica de Carlos Destrades (nonenine6534), con datos ficticios y sin instrucciones de armas ni datos reales.

## Problema que resuelve
Comparar equipos solo por puntos premia a quien se agota. Este simulador añade **eficiencia** (puntos por energía gastada) y la usa como desempate, para discutir rendimiento sostenible en un ejercicio.

## Cómo ejecutarlo
```bash
python3 main.py
python3 test_main.py
```
Sin dependencias externas (solo biblioteca estándar de Python).

## Ejemplo
La demo corre 5 rondas con semilla fija (resultado reproducible) y termina con un ranking como:
```text
Ranking final (puntos, nivel, eficiencia):
1. Unidad ...: ... pts, nivel ..., eficiencia ...
```
La semilla fija permite repetir el ejercicio y comparar cambios de reglas sin que el azar oculte el efecto.

## Mejora del 2026-12-27
- Nivel por equipo (inicial/intermedio/avanzado) y eficiencia puntos/energía.
- Ranking con desempate por eficiencia y validación de rondas/equipos.
- `test_main.py` con 3 pruebas (nivel, desempate y determinismo).
