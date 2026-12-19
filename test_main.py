from main import generar_password


def test_longitud_password():
    assert len(generar_password(12)) == 12
