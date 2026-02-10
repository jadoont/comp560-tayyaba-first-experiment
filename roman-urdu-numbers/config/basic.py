# Basic config for roman-urdu-numbers toy experiment (char-level)
out_dir = 'out/roman-urdu-basic-no-delimiter'
eval_interval = 50
eval_iters = 50
log_interval = 10

# data
dataset = 'basic'         # looks for data/basic/{train.bin,val.bin,meta.pkl}
gradient_accumulation_steps = 1
batch_size = 32
block_size = 128

# model
n_layer = 4
n_head = 4
n_embd = 128
dropout = 0.1
bias = False

# optimizer
learning_rate = 1e-3
max_iters = 2000           # debug run first
weight_decay = 1e-1
beta1 = 0.9
beta2 = 0.99
grad_clip = 1.0

# system
device = 'cpu'
compile = False
