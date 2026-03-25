# Machine Learning & Deep Learning Interview Guide

## Advanced Concepts for AI Engineer Roles

---

## Table of Contents

1. [Deep Learning Fundamentals](#deep-learning-fundamentals)
2. [Neural Network Architecture](#neural-network-architecture)
3. [Training Neural Networks](#training-neural-networks)
4. [Convolutional Neural Networks (CNN)](#convolutional-neural-networks-cnn)
5. [Recurrent Neural Networks (RNN)](#recurrent-neural-networks-rnn)
6. [Natural Language Processing](#natural-language-processing)
7. [Advanced Interview Questions](#advanced-interview-questions)
8. [Coding Interview Problems](#coding-interview-problems)

---

## Deep Learning Fundamentals

### Neural Networks Basics

**What is a Neural Network?**
```
Brain inspiration:
- Neurons: Connected units that process information
- Weights: Connection strengths
- Activation: Fire if input strong enough

Simple neuron (perceptron):
output = activation(w · x + b)

Where:
- w: weights (learnable parameters)
- x: inputs (features)
- b: bias (learnable offset)
- activation: non-linear function
```

**Why Non-linear Activation?**
```
Without activation:
y = w₁(w₂x + b₂) + b₁ = Wx + b (still linear)

Multiple linear layers = one linear layer (can't learn non-linear patterns)

With activation (ReLU, Sigmoid, Tanh):
Can approximate any function (Universal Approximation Theorem)
```

### Common Activation Functions

```
1. ReLU (Rectified Linear Unit)
   f(x) = max(0, x)
   
   Advantages: Simple, fast, prevents vanishing gradient
   Disadvantages: Dead ReLU problem (neurons die)
   
   Use: Default for hidden layers
   
   Variants:
   - LeakyReLU: f(x) = max(αx, x) where α is small (solves dead neuron)
   - ELU: Smooth version

2. Sigmoid
   f(x) = 1 / (1 + e^(-x))
   
   Output: 0 to 1 (probability)
   Disadvantages: Vanishing gradient problem
   
   Use: Binary classification output layer

3. Softmax
   f(x) = e^(x_i) / Σ e^(x_j)
   
   Output: Probability distribution over classes
   Use: Multi-class classification output layer

4. Tanh
   f(x) = (e^x - e^(-x)) / (e^x + e^(-x))
   
   Output: -1 to 1
   Similar to sigmoid, slightly better
   
   Use: LSTM, hidden layers in RNNs

5. Linear
   f(x) = x
   
   Use: Regression output layer
```

### Loss Functions

```
Classification:
1. Cross-Entropy Loss (binary)
   L = -[y*log(ŷ) + (1-y)*log(1-ŷ)]
   
   Suitable for sigmoid output
   Use: Binary classification

2. Categorical Cross-Entropy
   L = -Σ y_i * log(ŷ_i)
   
   Suitable for softmax output
   Use: Multi-class classification

Regression:
3. Mean Squared Error (MSE)
   L = Σ(y_i - ŷ_i)²
   
   Penalizes large errors heavily
   Use: Regression (sensitive to outliers)

4. Mean Absolute Error (MAE)
   L = Σ|y_i - ŷ_i|
   
   Robust to outliers
   Use: Regression

Custom:
5. Hinge Loss (SVM)
   L = max(0, 1 - y*ŷ)
   
   Use: Support vector machines
```

### Backpropagation

**Core Concept**: Calculate gradients of loss with respect to parameters

```
Forward pass:
x → Layer1 → Layer2 → ... → ŷ (predicted output)

Calculate loss:
loss = L(ŷ, y)

Backward pass (backpropagation):
∂L/∂w = ∂L/∂ŷ · ∂ŷ/∂w (chain rule)

Update weights:
w_new = w_old - α · ∂L/∂w

Where α is learning rate

Why it works:
- Calculates contribution of each weight to loss
- Gradient points in direction of steepest loss increase
- We go in opposite direction (gradient descent)
```

**Example: Simple 2-layer network**
```
Input x → W₁ → h → W₂ → ŷ

Forward:
h = relu(W₁x + b₁)
ŷ = sigmoid(W₂h + b₂)
loss = binary_crossentropy(ŷ, y)

Backward:
∂loss/∂W₂ = ∂loss/∂ŷ · ∂ŷ/∂z₂ · ∂z₂/∂W₂
∂loss/∂W₁ = ∂loss/∂ŷ · ∂ŷ/∂z₂ · ∂z₂/∂h · ∂h/∂W₁
```

---

## Neural Network Architecture

### Multi-Layer Perceptron (MLP)

```
Fully connected layers:
Each neuron connected to all neurons in next layer

Architecture design:
Input → Hidden1 → Hidden2 → Hidden3 → Output

Common choices:
- Input size: Based on features
- Hidden size: 64, 128, 256, 512 (rule of thumb: 2-3x input size)
- Number of layers: 1-5 for most problems
- Output size: 1 (regression/binary), C (C-class classification)

Example in PyTorch:
```python
import torch.nn as nn

class MLP(nn.Module):
    def __init__(self, input_size, hidden_size, output_size):
        super().__init__()
        self.fc1 = nn.Linear(input_size, hidden_size)
        self.relu = nn.ReLU()
        self.fc2 = nn.Linear(hidden_size, hidden_size)
        self.fc3 = nn.Linear(hidden_size, output_size)
    
    def forward(self, x):
        x = self.fc1(x)
        x = self.relu(x)
        x = self.fc2(x)
        x = self.relu(x)
        x = self.fc3(x)
        return x
```

### Batch Normalization

**Problem**: Internal covariate shift
- As training progresses, distribution of inputs to each layer changes
- Model has to constantly re-adapt

**Solution**: Normalize layer inputs

```python
import torch.nn as nn

class MLPWithBN(nn.Module):
    def __init__(self, input_size, hidden_size, output_size):
        super().__init__()
        self.fc1 = nn.Linear(input_size, hidden_size)
        self.bn1 = nn.BatchNorm1d(hidden_size)
        self.relu = nn.ReLU()
        
        self.fc2 = nn.Linear(hidden_size, hidden_size)
        self.bn2 = nn.BatchNorm1d(hidden_size)
        
        self.fc3 = nn.Linear(hidden_size, output_size)
    
    def forward(self, x):
        x = self.fc1(x)
        x = self.bn1(x)  # Normalize
        x = self.relu(x)
        
        x = self.fc2(x)
        x = self.bn2(x)
        x = self.relu(x)
        
        x = self.fc3(x)
        return x
```

**Benefits**:
- Allows higher learning rates
- Reduces sensitivity to weight initialization
- Acts as regularization
- Usually improves convergence

### Dropout

**Problem**: Overfitting
- Network memorizes training data
- Poor generalization

**Solution**: Dropout
- Randomly disable neurons during training
- Forces network to learn redundant features
- At test time, use all neurons (scale by dropout rate)

```python
import torch.nn as nn

class MLPWithDropout(nn.Module):
    def __init__(self, input_size, hidden_size, output_size, dropout_rate=0.5):
        super().__init__()
        self.fc1 = nn.Linear(input_size, hidden_size)
        self.relu = nn.ReLU()
        self.dropout = nn.Dropout(dropout_rate)
        
        self.fc2 = nn.Linear(hidden_size, hidden_size)
        self.fc3 = nn.Linear(hidden_size, output_size)
    
    def forward(self, x):
        x = self.fc1(x)
        x = self.relu(x)
        x = self.dropout(x)  # Dropout applied here
        
        x = self.fc2(x)
        x = self.relu(x)
        x = self.dropout(x)
        
        x = self.fc3(x)
        return x
```

**Dropout rate**:
- Too low (0.1): Insufficient regularization
- Too high (0.9): Underfitting
- Typical: 0.3-0.5

---

## Training Neural Networks

### Optimizers

#### **Gradient Descent**
```
w_new = w_old - α * ∇L

Simple, but slow and can get stuck in local minima
Learning rate α is critical:
- Too high: Oscillates, diverges
- Too low: Too slow
```

#### **Momentum**
```
velocity = β * velocity + (1-β) * ∇L
w_new = w_old - α * velocity

β: momentum coefficient (typically 0.9)
- Accelerates in consistent direction
- Smooths oscillations
- Converges faster than vanilla SGD
```

#### **Adam (Adaptive Moment Estimation)**
```
Most popular optimizer for deep learning

Combines:
- Momentum: Exponential moving average of gradients
- RMSprop: Adaptive learning rate per parameter

m_t = β₁ * m_{t-1} + (1-β₁) * ∇L
v_t = β₂ * v_{t-1} + (1-β₂) * (∇L)²
w_new = w_old - α * m_t / (√v_t + ε)

β₁: 0.9 (momentum)
β₂: 0.999 (RMSprop)
α: learning rate (typically 0.001)
ε: small constant (prevents division by zero)
```

**Comparison**:
```
SGD + Momentum: Fast, requires careful learning rate tuning
Adam: Faster convergence, less tuning, often first choice
RMSprop: Good for RNNs

Modern practice:
- Start with Adam
- If not working, try SGD with momentum
- Experiment with learning rate
```

### Learning Rate Scheduling

**Problem**: Fixed learning rate suboptimal
- Start high: Fast initial progress
- Later: Needs lower rate for fine-tuning

**Solutions**:

```python
import torch

optimizer = torch.optim.Adam(model.parameters(), lr=0.001)
scheduler = torch.optim.lr_scheduler.StepLR(optimizer, step_size=10, gamma=0.1)

for epoch in range(100):
    # Training
    train(epoch)
    
    # Update learning rate
    scheduler.step()

# Other scheduling strategies:
# - ExponentialLR: α_new = α_old * γ
# - CosineAnnealingLR: Cosine decay
# - ReduceLROnPlateau: Reduce if val loss doesn't improve
# - Warm restart: Reset learning rate periodically
```

### Training Loop

```python
import torch
import torch.nn as nn
from torch.utils.data import DataLoader

def train_epoch(model, dataloader, optimizer, loss_fn):
    model.train()  # Set to training mode (enables dropout, batch norm)
    total_loss = 0
    
    for batch_X, batch_y in dataloader:
        # Forward pass
        predictions = model(batch_X)
        loss = loss_fn(predictions, batch_y)
        
        # Backward pass
        optimizer.zero_grad()  # Clear previous gradients
        loss.backward()  # Compute gradients
        optimizer.step()  # Update weights
        
        total_loss += loss.item()
    
    return total_loss / len(dataloader)

def validate(model, dataloader, loss_fn):
    model.eval()  # Set to evaluation mode
    total_loss = 0
    
    with torch.no_grad():  # Don't compute gradients
        for batch_X, batch_y in dataloader:
            predictions = model(batch_X)
            loss = loss_fn(predictions, batch_y)
            total_loss += loss.item()
    
    return total_loss / len(dataloader)

# Main training loop
model = MLP(input_size=10, hidden_size=64, output_size=2)
optimizer = torch.optim.Adam(model.parameters(), lr=0.001)
loss_fn = nn.CrossEntropyLoss()

train_loader = DataLoader(train_data, batch_size=32)
val_loader = DataLoader(val_data, batch_size=32)

best_val_loss = float('inf')
patience = 10
patience_counter = 0

for epoch in range(100):
    train_loss = train_epoch(model, train_loader, optimizer, loss_fn)
    val_loss = validate(model, val_loader, loss_fn)
    
    print(f"Epoch {epoch}: Train loss {train_loss:.4f}, Val loss {val_loss:.4f}")
    
    # Early stopping
    if val_loss < best_val_loss:
        best_val_loss = val_loss
        patience_counter = 0
        torch.save(model.state_dict(), 'best_model.pth')  # Save best model
    else:
        patience_counter += 1
        if patience_counter >= patience:
            print("Early stopping")
            break

# Load best model
model.load_state_dict(torch.load('best_model.pth'))
```

---

## Convolutional Neural Networks (CNN)

### Architecture

**Why CNN?**
```
For images:
- Fully connected: Too many parameters
  (224×224×3 image = 150k neurons in first layer!)
- Local connectivity: Pixels close together more important
- Shared weights: Same features appear in different places

CNN solution:
- Convolutional layers: Learn local patterns
- Pooling: Reduce dimensionality
- Local connectivity + weight sharing = Fewer parameters
```

**Convolution Operation**:
```
Filter (kernel): Small matrix (e.g., 3×3)
Slides over image, computes dot product
Output: Feature map showing where pattern appears

Example 3×3 filter on 5×5 input:
Input:          Filter:      After 1 position:
[1 2 3 4 5]    [1 0       [1*1+2*0+3*1 ...
 2 3 4 5 6     0 0 1]     ...
 3 4 5 6 7
 4 5 6 7 8
 5 6 7 8 9]

Output size: (H - kernel_size + 2*padding) / stride + 1

Common parameters:
- Kernel size: 3×3 or 5×5
- Stride: 1 or 2 (skip pixels)
- Padding: Add zeros to maintain size
- Number of filters: 32, 64, 128, ...
```

### CNN in PyTorch

```python
import torch.nn as nn

class CNN(nn.Module):
    def __init__(self):
        super().__init__()
        
        # Convolutional layers
        self.conv1 = nn.Conv2d(in_channels=3, out_channels=32, 
                               kernel_size=3, padding=1)
        self.relu = nn.ReLU()
        self.pool = nn.MaxPool2d(kernel_size=2, stride=2)
        
        self.conv2 = nn.Conv2d(in_channels=32, out_channels=64, 
                               kernel_size=3, padding=1)
        
        # Fully connected layers
        self.flatten = nn.Flatten()
        self.fc1 = nn.Linear(64 * 56 * 56, 128)  # Adjust based on image size
        self.fc2 = nn.Linear(128, 10)  # 10 classes
    
    def forward(self, x):
        # Input: (batch_size, 3, 224, 224)
        x = self.conv1(x)  # (B, 32, 224, 224)
        x = self.relu(x)
        x = self.pool(x)   # (B, 32, 112, 112)
        
        x = self.conv2(x)  # (B, 64, 112, 112)
        x = self.relu(x)
        x = self.pool(x)   # (B, 64, 56, 56)
        
        x = self.flatten(x)  # (B, 64*56*56)
        x = self.fc1(x)
        x = self.relu(x)
        x = self.fc2(x)  # (B, 10)
        return x
```

### Transfer Learning

**Key Idea**: Use pre-trained models as starting point

```
Benefits:
- Faster training
- Needs less data
- Often better performance
- Models already learned general features

Pre-trained models:
- ImageNet: ResNet, VGG, EfficientNet, Vision Transformer
- Pre-trained on millions of images
- First layers learn low-level features (edges, textures)
- Deeper layers learn high-level features (objects)

Strategy:
1. Load pre-trained model
2. Freeze early layers (don't update weights)
3. Replace final layers for your task
4. Fine-tune with small learning rate
```

```python
import torchvision.models as models

# Load pre-trained model
model = models.resnet50(pretrained=True)

# Freeze early layers
for param in model.layer1.parameters():
    param.requires_grad = False
for param in model.layer2.parameters():
    param.requires_grad = False

# Replace final layer for your task
num_classes = 10
in_features = model.fc.in_features
model.fc = nn.Linear(in_features, num_classes)

# Only final layer will be trained with normal learning rate
# Other layers fine-tuned with very small learning rate

optimizer = torch.optim.Adam([
    {'params': model.fc.parameters(), 'lr': 0.001},
    {'params': model.layer3.parameters(), 'lr': 0.00001},
    {'params': model.layer4.parameters(), 'lr': 0.00001},
], lr=0)
```

---

## Recurrent Neural Networks (RNN)

### Why RNN?

**Sequential data**: Depend on past inputs
```
Examples:
- Language: "The cat sat on the..." → [dog, mat, floor, ...]
- Time series: Stock prices depend on history
- Speech: Audio frames depend on previous frames

RNN solution:
- Hidden state (h_t): Remembers previous inputs
- Process sequence one step at a time
- Update hidden state at each step
```

### Simple RNN

```
h_t = tanh(W_ih * x_t + W_hh * h_{t-1} + b)
y_t = W_ho * h_t + b_o

Problems:
- Vanishing gradient: Gradients shrink as they backprop
- Can't learn long-term dependencies
- Maximum useful context: ~10-20 steps
```

### LSTM (Long Short-Term Memory)

**Solution to vanishing gradient**:
```
Cell state (C_t): Long-term memory
Hidden state (h_t): Short-term output

Forget gate: What to forget from cell state
f_t = σ(W_f * [h_{t-1}, x_t] + b_f)

Input gate: What new info to add
i_t = σ(W_i * [h_{t-1}, x_t] + b_i)
C̃_t = tanh(W_c * [h_{t-1}, x_t] + b_c)

Update cell state:
C_t = f_t * C_{t-1} + i_t * C̃_t

Output gate: What to output
o_t = σ(W_o * [h_{t-1}, x_t] + b_o)
h_t = o_t * tanh(C_t)
```

### LSTM in PyTorch

```python
import torch.nn as nn

class LSTMModel(nn.Module):
    def __init__(self, vocab_size, embedding_dim, hidden_dim, output_dim):
        super().__init__()
        
        self.embedding = nn.Embedding(vocab_size, embedding_dim)
        self.lstm = nn.LSTM(embedding_dim, hidden_dim, batch_first=True)
        self.dropout = nn.Dropout(0.3)
        self.fc = nn.Linear(hidden_dim, output_dim)
    
    def forward(self, x):
        # x: (batch_size, seq_length)
        embedded = self.embedding(x)  # (B, seq_len, embedding_dim)
        
        outputs, (hidden, cell) = self.lstm(embedded)
        # outputs: (B, seq_len, hidden_dim)
        # hidden: (1, B, hidden_dim) - last hidden state
        
        hidden = self.dropout(hidden.squeeze(0))  # (B, hidden_dim)
        logits = self.fc(hidden)  # (B, output_dim)
        
        return logits
```

### GRU (Gated Recurrent Unit)

```
Simpler than LSTM:
- Reset gate: r_t = σ(W_r * [h_{t-1}, x_t])
- Update gate: z_t = σ(W_z * [h_{t-1}, x_t])
- Candidate hidden: h̃_t = tanh(W_h * [r_t * h_{t-1}, x_t])
- Update: h_t = (1 - z_t) * h_{t-1} + z_t * h̃_t

Fewer parameters than LSTM:
- Similar performance
- Faster training
- Good for small datasets
```

---

## Natural Language Processing

### Word Embeddings

**Problem**: Words are discrete, need numerical representation

**Solution**: Word embeddings
```
One-hot encoding: Sparse, huge vectors
["cat"] = [0, 0, 1, 0, ...]

Word embeddings: Dense, small vectors
["cat"] = [0.2, 0.5, 0.1, ...]

Pre-trained embeddings:
- Word2Vec: Skip-gram and CBOW
- GloVe: Global Vectors
- FastText: Handles out-of-vocabulary words
- ELMo: Contextual embeddings
- BERT/GPT: Transformer-based contextual embeddings
```

### Transformer Architecture

**Attention Mechanism**:
```
Key insight: Not all words equally important

Self-Attention:
For each word, compute:
- Query (Q): What info do I need?
- Key (K): What info do I have?
- Value (V): What's my content?

Attention(Q, K, V) = softmax(Q * K^T / √d_k) * V

Scaled by √d_k to prevent saturation
```

**Why Transformers?**
```
Advantages over RNN:
- Parallel processing (RNN is sequential)
- Longer context (RNN suffers from vanishing gradient)
- Positional encoding: Can know word positions
- Self-attention: Can attend to multiple positions

Models:
- BERT: Bidirectional, good for classification
- GPT: Unidirectional, good for generation
- T5: Seq2seq, good for translation, summarization
```

### Using Pre-trained Models

```python
from transformers import BertTokenizer, BertModel

# Load pre-trained model and tokenizer
tokenizer = BertTokenizer.from_pretrained('bert-base-uncased')
model = BertModel.from_pretrained('bert-base-uncased')

# Tokenize and encode
text = "Hello, how are you?"
tokens = tokenizer.encode(text, return_tensors='pt')
# tokens: [[101, 7592, 1010, 2129, 2054, 2572, 1029, 102]]

# Get embeddings
with torch.no_grad():
    outputs = model(tokens)
    last_hidden_state = outputs.last_hidden_state
    # Shape: (1, seq_length, 768) - contextual embeddings!

# For classification task:
output = model(tokens, output_hidden_states=True)
cls_token = last_hidden_state[0, 0]  # [CLS] token representation
# Use this for classification prediction

# Fine-tuning:
model = BertForSequenceClassification.from_pretrained('bert-base-uncased', num_labels=2)
optimizer = torch.optim.Adam(model.parameters(), lr=2e-5)
# Train with small learning rate (2e-5 instead of usual 0.001)
```

---

## Advanced Interview Questions

### Q1: Explain vanishing gradient problem
```
Problem:
- Gradients computed via chain rule in backprop
- Multiplying many small numbers (< 1) = very small result
- In RNNs, gradients shrink as we go back in time
- After ~20 steps, gradient ≈ 0, weights can't update

Formula:
∂L/∂h_1 = ∂L/∂h_T · ∂h_T/∂h_{T-1} · ... · ∂h_2/∂h_1

If |∂h_t/∂h_{t-1}| < 1, product shrinks exponentially

Solutions:
1. LSTM/GRU: Additive connections bypass multiplication
2. Gradient clipping: Clip gradients if too large or small
3. Better initialization: Xavier/He initialization
4. Batch normalization: Normalize layer inputs
5. Residual connections: Skip connections add gradients

Code (gradient clipping):
```python
torch.nn.utils.clip_grad_norm_(model.parameters(), max_norm=1.0)
```

### Q2: What's the difference between LSTM and GRU?
```
LSTM (4 gates):
- Forget gate
- Input gate
- Output gate
- Cell state

More parameters, captures more complex patterns
Better when you have lots of data

GRU (2 gates):
- Reset gate
- Update gate

Fewer parameters, faster training
Better for small datasets

In practice:
- Try GRU first (simpler)
- Use LSTM if not working well
- Modern: Use Transformer instead of both
```

### Q3: How do you prevent overfitting in deep learning?
```
1. Regularization
   - L1/L2 weight decay
   - Dropout
   - Early stopping
   
2. Data augmentation
   - Images: Rotate, flip, crop, color jitter
   - Text: Paraphrase, synonym replacement, back-translation
   - Time series: Jittering, scaling, rotation
   
3. Architecture
   - Simpler model (fewer layers, fewer units)
   - Shared weights (convolutions, embeddings)
   
4. Training
   - More data
   - Batch normalization
   - Ensemble methods
   
5. Validation
   - Monitor validation loss
   - Early stopping when validation loss increases
   - Use cross-validation
```

### Q4: Explain attention mechanism
```
Problem with RNNs:
- Fixed context window
- All words compressed into fixed vector
- Can forget important information

Attention solution:
For each output word, attend to relevant input words

Types:
1. Additive (Bahdanau):
   score = v^T * tanh(W * [h, s])

2. Multiplicative (Luong):
   score = h * W * s

3. Self-attention (Transformer):
   Attend to all positions in same sequence

Key benefits:
- Each output can attend to different parts of input
- Interpretable (attention weights show what matters)
- Parallelizable (unlike RNN)
- Captures long-range dependencies

Used in:
- Machine translation (attend to relevant source words)
- Question answering (attend to relevant documents)
- Image classification (attend to important regions)
```

### Q5: How does batch normalization help?
```
Problem: Internal covariate shift
- Distribution of layer inputs changes during training
- Model constantly readjusting

Solution: Normalize each layer's input
- Subtract mean, divide by std
- Learned scale and shift (γ, β)

Benefits:
1. Faster training: Higher learning rates possible
2. Less sensitive to weight initialization
3. Acts as regularization: Slightly noisy (batch statistics vary)
4. Smoother loss landscape
5. Reduces internal covariate shift

Cost:
- Adds computation
- Training and inference modes different
- Batch size matters (small batches = noisy estimates)

Usage:
```python
nn.BatchNorm1d(num_features=64)
nn.BatchNorm2d(num_features=64)  # For conv layers
```

How it works:
x_normalized = (x - mean) / √(var + ε)
x_scaled = γ * x_normalized + β

Where γ and β are learned parameters

Why ε (small constant)?
- Prevents division by very small numbers
- Numerical stability
```

---

## Coding Interview Problems

### Problem 1: Implement Softmax

```python
def softmax(x):
    """
    Compute softmax of input vector
    softmax(x_i) = e^x_i / Σ e^x_j
    """
    import numpy as np
    
    # Numerical stability: subtract max
    x = x - np.max(x)
    exp_x = np.exp(x)
    return exp_x / np.sum(exp_x)

# Test
x = np.array([1, 2, 3])
print(softmax(x))  # [0.09003057, 0.24472146, 0.66524797]
print(np.sum(softmax(x)))  # 1.0
```

### Problem 2: Implement ReLU and its derivative

```python
def relu(x):
    """ReLU activation: max(0, x)"""
    return np.maximum(0, x)

def relu_derivative(x):
    """Derivative: 1 if x > 0, else 0"""
    return (x > 0).astype(float)

# Test
x = np.array([-2, -1, 0, 1, 2])
print(relu(x))  # [0, 0, 0, 1, 2]
print(relu_derivative(x))  # [0, 0, 0, 1, 1]
```

### Problem 3: Implement batch normalization

```python
def batch_norm(x, gamma, beta, running_mean, running_var, 
               epsilon=1e-5, momentum=0.9, is_training=True):
    """
    Batch normalization forward pass
    """
    if is_training:
        # Compute batch mean and variance
        batch_mean = np.mean(x, axis=0, keepdims=True)
        batch_var = np.var(x, axis=0, keepdims=True)
        
        # Update running statistics (exponential moving average)
        running_mean = momentum * running_mean + (1 - momentum) * batch_mean
        running_var = momentum * running_var + (1 - momentum) * batch_var
        
        # Normalize
        x_normalized = (x - batch_mean) / np.sqrt(batch_var + epsilon)
    else:
        # Use running statistics at inference time
        x_normalized = (x - running_mean) / np.sqrt(running_var + epsilon)
    
    # Scale and shift
    output = gamma * x_normalized + beta
    
    return output, running_mean, running_var

# Test
x = np.random.randn(32, 64)  # batch_size=32, features=64
gamma = np.ones(64)
beta = np.zeros(64)
running_mean = np.zeros(64)
running_var = np.ones(64)

output, running_mean, running_var = batch_norm(
    x, gamma, beta, running_mean, running_var
)
```

### Problem 4: Implement CrossEntropyLoss

```python
def cross_entropy_loss(logits, targets):
    """
    Cross-entropy loss
    logits: (batch_size, num_classes)
    targets: (batch_size,) - integer class labels
    
    Returns: scalar loss
    """
    batch_size = logits.shape[0]
    
    # Softmax
    exp_logits = np.exp(logits - np.max(logits, axis=1, keepdims=True))
    softmax_probs = exp_logits / np.sum(exp_logits, axis=1, keepdims=True)
    
    # Cross-entropy
    # L = -log(softmax_probs[i, targets[i]])
    loss = -np.log(softmax_probs[range(batch_size), targets])
    
    return np.mean(loss)

# Test
logits = np.array([[2.0, 1.0, 0.1],
                   [1.0, 3.0, 0.2]])
targets = np.array([0, 1])
loss = cross_entropy_loss(logits, targets)
print(f"Loss: {loss:.4f}")
```

### Problem 5: Implement basic backpropagation

```python
class SimpleNeuralNetwork:
    def __init__(self, input_size, hidden_size, output_size):
        # Initialize weights and biases
        self.W1 = np.random.randn(input_size, hidden_size) * 0.01
        self.b1 = np.zeros((1, hidden_size))
        self.W2 = np.random.randn(hidden_size, output_size) * 0.01
        self.b2 = np.zeros((1, output_size))
    
    def forward(self, X):
        # Forward pass
        self.z1 = X @ self.W1 + self.b1
        self.a1 = np.maximum(0, self.z1)  # ReLU
        self.z2 = self.a1 @ self.W2 + self.b2
        return self.z2
    
    def backward(self, X, y, learning_rate=0.01):
        """
        Backward pass with gradient descent update
        y: one-hot encoded targets
        """
        batch_size = X.shape[0]
        
        # Output layer gradient
        dz2 = self.z2 - y  # For softmax cross-entropy
        dW2 = self.a1.T @ dz2 / batch_size
        db2 = np.sum(dz2, axis=0, keepdims=True) / batch_size
        
        # Hidden layer gradient
        da1 = dz2 @ self.W2.T
        dz1 = da1 * (self.z1 > 0)  # ReLU derivative
        dW1 = X.T @ dz1 / batch_size
        db1 = np.sum(dz1, axis=0, keepdims=True) / batch_size
        
        # Update weights
        self.W1 -= learning_rate * dW1
        self.b1 -= learning_rate * db1
        self.W2 -= learning_rate * dW2
        self.b2 -= learning_rate * db2
    
    def predict(self, X):
        z2 = self.forward(X)
        return np.argmax(z2, axis=1)

# Train
model = SimpleNeuralNetwork(2, 4, 3)
X = np.random.randn(100, 2)
y = np.random.randint(0, 3, 100)
y_onehot = np.eye(3)[y]

for epoch in range(100):
    logits = model.forward(X)
    model.backward(X, y_onehot)
    
    if epoch % 20 == 0:
        loss = np.mean(-np.log(
            np.exp(logits) / np.sum(np.exp(logits), axis=1, keepdims=True)
            [range(len(y)), y] + 1e-10
        ))
        print(f"Epoch {epoch}, Loss: {loss:.4f}")
```

---

**End of Deep Learning Interview Guide**

Master these concepts and you're ready for advanced ML interviews! 🚀
