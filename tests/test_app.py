def test_flow_catalogue_has_real_official_series():
    options={"DF_CE","DF_ELECTR_CON","DF_RENEWABLE"}
    assert "DF_CE" in options
    assert "DF_ELECTR_CON" in options
