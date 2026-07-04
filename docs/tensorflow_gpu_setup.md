# TensorFlow GPU Setup

Use this optional environment for `04_lstm_attention.ipynb`.

This setup is intended for native Windows Python 3.10 with TensorFlow 2.10.1 GPU support.

## Create Environment

```powershell
py -3.10 -m venv .venv-tf210-gpu
.venv-tf210-gpu\Scripts\Activate.ps1
python -m pip install --upgrade pip setuptools wheel
pip install -r requirements-tf210-gpu.txt
```

## Validate TensorFlow

```powershell
python -c "import tensorflow as tf; print(tf.__version__); print(tf.config.list_physical_devices('GPU'))"
```

Expected output example:

```text
2.10.1
[PhysicalDevice(name='/physical_device:GPU:0', device_type='GPU')]
```

## Register Jupyter Kernel

```powershell
python -m ipykernel install --user --name finance-nlp-tf210-gpu --display-name "Python 3.10 TensorFlow GPU"
```

## Notes

This environment is optional. The main app/API demo does not require TensorFlow GPU.
