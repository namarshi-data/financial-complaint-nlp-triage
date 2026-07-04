# PyTorch Transformer GPU Setup

Use this optional environment for `05_transformer_models.ipynb`.

## Create Environment

```powershell
py -3.10 -m venv .venv-transformers-gpu
.venv-transformers-gpu\Scripts\Activate.ps1
python -m pip install --upgrade pip setuptools wheel
pip install -r requirements-transformers-gpu.txt
```

## Validate PyTorch CUDA

```powershell
python -c "import torch; print(torch.__version__); print(torch.cuda.is_available()); print(torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'No GPU')"
```

Expected output example:

```text
True
NVIDIA GeForce RTX 2070
```

## Register Jupyter Kernel

```powershell
python -m ipykernel install --user --name finance-nlp-transformers-gpu --display-name "Python 3.10 PyTorch Transformers GPU"
```

## Notes

This environment is optional. The main app/API demo uses the baseline model and does not require transformer GPU dependencies.
