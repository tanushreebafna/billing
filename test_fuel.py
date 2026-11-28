from fuel import calculate_fueltype


def test_calculate_fueltype(monkeypatch, capsys):
    inputs = iter(["10", "100", "petrol"])

    monkeypatch.setattr("builtins.input", lambda prompt: next(inputs))

    calculate_fueltype()

    output = capsys.readouterr().out

    assert "Quantity in litres: 10.0" 
    assert "Price per litre: 100.0" 
    assert "Petrol/Diesel: petrol" 
    assert "Total fuel cost: 1000.0"