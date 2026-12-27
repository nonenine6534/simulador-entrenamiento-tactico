from main import Equipo, ranking, simular
def test_nivel_y_eficiencia():
    e=Equipo("X",energia=50,puntos=80); assert e.nivel=="avanzado" and e.eficiencia==1.6
    assert Equipo("Y").eficiencia==0.0
def test_ranking_desempata_por_eficiencia():
    a=Equipo("A",energia=50,puntos=50); b=Equipo("B",energia=80,puntos=50)
    assert ranking([a,b])[0].nombre=="B"
def test_simulacion_determinista_y_validacion():
    assert [e.puntos for e in simular(3,42)]==[e.puntos for e in simular(3,42)]
    try: simular(0); assert False
    except ValueError: pass
if __name__=="__main__":
    test_nivel_y_eficiencia(); test_ranking_desempata_por_eficiencia(); test_simulacion_determinista_y_validacion(); print("OK 3 pruebas")
