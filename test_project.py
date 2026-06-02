from project import option_Taker, total_space,reference_taker,dimension_validator
import pytest



def test_option_Taker(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "1")
    assert option_Taker("anything") == 1

def test_option_Taker_invalid(monkeypatch):
    inputs = iter(["yes", "two", "2"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    assert option_Taker("anything") == 2

def test_option_Taker_cero(monkeypatch):
    inputs = iter(["0", "-3", "5"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    assert option_Taker("anything") == 5

###

def test_total_space():
    assert total_space(20,10,30,13) == 0.078

def test_total_space_cero():
    assert total_space(20,10,0,13) == 0

def test_total_space_invalid():
    with pytest.raises(TypeError):
        total_space("twenty",10,"two",13)

###

def test_reference_taker(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "tvs_001")
    assert reference_taker("anything") == "tvs_001"

def test_reference_taker_invalid(monkeypatch):
    inputs = iter(["312TVS", "ER_99","", "DVD_009"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    assert reference_taker("anything") == "DVD_009"

###

def test_dimension_validator():
    assert dimension_validator("10x20x30") == (True,('10','20','30'))

def test_dimension_validator_format():
    assert dimension_validator("10.20.30") == (False,[])

def test_dimension_validator_2dim():
    assert dimension_validator("10x20") == (False,[])

def test_dimension_validator_moredata():
    assert dimension_validator("10x20x40 cm") == (False,[])
