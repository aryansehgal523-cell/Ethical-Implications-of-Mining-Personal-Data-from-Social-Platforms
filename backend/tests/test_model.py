from train import generate_synthetic_data, train_and_save
import os


def test_synthetic_data():
    X, y = generate_synthetic_data(n=100)
    assert len(X) == 100
    assert len(y) == 100


def test_train_and_save(tmp_path):
    path = tmp_path / 'm' / 'model.pkl'
    path.parent.mkdir(parents=True, exist_ok=True)
    train_and_save(model_path=str(path))
    assert path.exists()
