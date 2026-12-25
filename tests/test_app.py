import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pandas as pd
import pytest
from data_utils import parse_period, prepare_energy_observations

def test_parse_period_supports_month_and_year_formats():
    result=parse_period(pd.Series(["2024","2024-02","2024-03-15"]))
    assert result.notna().all()
    assert result.dt.strftime("%Y-%m").tolist()==["2024-01","2024-02","2024-03"]

def test_prepare_energy_observations_preserves_numeric_source_values():
    raw=pd.DataFrame({"TIME_PERIOD":["2023","2024"],"OBS_VALUE":["1,250","1400"]})
    out=prepare_energy_observations(raw,"TIME_PERIOD","OBS_VALUE")
    assert out["value"].tolist()==[1250,1400]

def test_prepare_energy_observations_rejects_unusable_rows():
    raw=pd.DataFrame({"period":["unknown"],"value":["n/a"]})
    with pytest.raises(ValueError,match="No valid"):
        prepare_energy_observations(raw,"period","value")
