import pandas as pd
import pytest

@pytest.fixture
def mini_df():
    return pd.DataFrame([
        {"id":1,"name":"Quantum","yearpublished":2013,"minplayers":2,"maxplayers":4,"playingtime":30},
        {"id":2,"name":"Quantum","yearpublished":1981,"minplayers":2,"maxplayers":6,"playingtime":60},
        {"id":3,"name":"Quadrant","yearpublished":2015,"minplayers":2,"maxplayers":4,"playingtime":45},
    ])
