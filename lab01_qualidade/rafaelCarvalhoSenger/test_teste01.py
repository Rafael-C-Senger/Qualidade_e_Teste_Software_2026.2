from teste01 import soma, eh_maior_de_idade

def test_soma():
    assert soma(2, 3) == 5

def test_eh_maior_de_idade():
    assert eh_maior_de_idade(13) == False
