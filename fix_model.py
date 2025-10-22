import h5py
import json
from tensorflow.keras.models import model_from_json

# Step 1: Load the model configuration from the HDF5 file
with h5py.File('final_model.h5', 'r') as f:
    model_config_str = f.attrs['model_config']
    model_config = json.loads(model_config_str)  # No need to decode

# Step 2: Remove the 'groups' argument from DepthwiseConv2D layers
for layer in model_config['config']['layers']:
    if layer['class_name'] == 'DepthwiseConv2D':
        if 'groups' in layer['config']:
            del layer['config']['groups']

# Step 3: Save the modified configuration
modified_model_config = json.dumps(model_config)

# Step 4: Recreate the model from the modified configuration
model = model_from_json(modified_model_config)

# Step 5: Load the model weights from the HDF5 file
with h5py.File('final_model.h5', 'r') as f:
    for layer in model.layers:
        layer_name = layer.name
        if layer_name in f['model_weights']:
            g = f['model_weights'][layer_name]
            weights = [g[name][()] for name in g]
            layer.set_weights(weights)

# Step 6: Save the modified model
model.save('modified_model.h5')
