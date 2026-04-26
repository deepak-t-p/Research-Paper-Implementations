import torch
if torch.cuda.is_available():
    print("CUDA is available. PyTorch can use the GPU.")
    print("Number of available GPUs:", torch.cuda.device_count())
    print("Current GPU Name:", torch.cuda.get_device_name(0)) # Get name of the first GPU
else:
    print("CUDA is not available. PyTorch is likely using the CPU.")
