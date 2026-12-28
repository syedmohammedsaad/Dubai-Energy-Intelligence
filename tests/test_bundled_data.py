from pathlib import Path
import pandas as pd

def test_bundled_energy_extracts_have_expected_coverage_and_units():
    root=Path(__file__).resolve().parents[1]/"data"
    consumption=pd.read_csv(root/"consumption_uae_sector.csv")
    generation=pd.read_csv(root/"generation_uae_fuel.csv")
    assert consumption.year.min()==2012 and consumption.year.max()==2023
    assert generation.year.min()==2021 and generation.year.max()==2023
    assert set(generation.fuel)=={"Natural gas","Nuclear","Solar","Total"}
    assert consumption.value_gwh.gt(0).all()
    assert generation.value_gwh.ge(0).all()
