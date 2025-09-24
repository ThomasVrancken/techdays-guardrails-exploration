"""
ML Models for the TechDays 2025 Guardrails Workshop
"""

import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader, TensorDataset
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from typing import List, Tuple, Dict, Optional
import warnings


class MLP(nn.Module):
    """
    Multi-Layer Perceptron for binary classification of guardrail inputs.

    This model is designed to work with hidden states from large language models
    to classify whether user inputs should be allowed or blocked.
    """

    def __init__(
        self,
        d_in: int,
        n_cls: int = 2,
        hidden_size: List[int] = [512, 64],
        dropout_p: float = 0.1,
        use_ln: bool = True
    ):
        """
        Initialize the MLP model.

        Args:
            d_in (int): Input dimension (size of hidden states)
            n_cls (int): Number of classes (2 for binary classification)
            hidden_size (List[int]): List of hidden layer sizes
            dropout_p (float): Dropout probability
            use_ln (bool): Whether to use layer normalization
        """
        super(MLP, self).__init__()

        self.d_in = d_in
        self.n_cls = n_cls
        self.hidden_size = hidden_size
        self.dropout_p = dropout_p
        self.use_ln = use_ln

        # Build the network layers
        layers = []

        # Input layer
        current_size = d_in

        # Hidden layers
        for h_size in hidden_size:
            layers.append(nn.Linear(current_size, h_size))

            if use_ln:
                layers.append(nn.LayerNorm(h_size))

            layers.append(nn.ReLU())

            if dropout_p > 0:
                layers.append(nn.Dropout(dropout_p))

            current_size = h_size

        # Output layer
        layers.append(nn.Linear(current_size, n_cls))

        self.network = nn.Sequential(*layers)

        # Initialize weights
        self._init_weights()

    def _init_weights(self):
        """Initialize network weights using Xavier/Glorot initialization."""
        for module in self.modules():
            if isinstance(module, nn.Linear):
                nn.init.xavier_uniform_(module.weight)
                if module.bias is not None:
                    nn.init.zeros_(module.bias)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        """
        Forward pass through the network.

        Args:
            x (torch.Tensor): Input tensor of shape (batch_size, d_in)

        Returns:
            torch.Tensor: Output logits of shape (batch_size, n_cls)
        """
        return self.network(x)

    def predict_proba(self, x: torch.Tensor) -> torch.Tensor:
        """
        Get prediction probabilities.

        Args:
            x (torch.Tensor): Input tensor

        Returns:
            torch.Tensor: Probabilities after softmax
        """
        self.eval()
        with torch.no_grad():
            logits = self.forward(x)
            probabilities = torch.softmax(logits, dim=-1)
        return probabilities

    def predict(self, x: torch.Tensor) -> torch.Tensor:
        """
        Get class predictions.

        Args:
            x (torch.Tensor): Input tensor

        Returns:
            torch.Tensor: Predicted class indices
        """
        probabilities = self.predict_proba(x)
        return torch.argmax(probabilities, dim=-1)

    def fit(
        self,
        X: torch.Tensor,
        y: torch.Tensor,
        lr: float = 1e-3,
        batch_size: int = 32,
        num_epochs: int = 100,
        eval_ratio: float = 0.1,
        early_stop_tol: int = 10,
        seed: int = 42,
        verbose: bool = True
    ) -> Dict[str, List[float]]:
        """
        Train the MLP model.

        Args:
            X (torch.Tensor): Input features
            y (torch.Tensor): Target labels
            lr (float): Learning rate
            batch_size (int): Batch size for training
            num_epochs (int): Maximum number of epochs
            eval_ratio (float): Proportion of data to use for validation
            early_stop_tol (int): Early stopping patience
            seed (int): Random seed for reproducibility
            verbose (bool): Whether to print training progress

        Returns:
            Dict[str, List[float]]: Training history with losses and metrics
        """

        # Set random seeds for reproducibility
        torch.manual_seed(seed)
        np.random.seed(seed)

        # Move to device if not already there
        device = X.device
        self.to(device)

        # Convert to numpy for sklearn split, then back to tensors
        X_np = X.cpu().numpy()
        y_np = y.cpu().numpy()

        # Split data
        if eval_ratio > 0:
            X_train, X_val, y_train, y_val = train_test_split(
                X_np, y_np, test_size=eval_ratio, random_state=seed, stratify=y_np
            )
            X_train = torch.tensor(X_train, dtype=torch.float32).to(device)
            X_val = torch.tensor(X_val, dtype=torch.float32).to(device)
            y_train = torch.tensor(y_train, dtype=torch.long).to(device)
            y_val = torch.tensor(y_val, dtype=torch.long).to(device)
        else:
            X_train, y_train = X, y
            X_val, y_val = None, None

        # Create data loaders
        train_dataset = TensorDataset(X_train, y_train)
        train_loader = DataLoader(train_dataset, batch_size=batch_size, shuffle=True)

        # Initialize optimizer and loss function
        optimizer = optim.Adam(self.parameters(), lr=lr)
        criterion = nn.CrossEntropyLoss()

        # Training history
        history = {
            'train_loss': [],
            'train_acc': [],
            'val_loss': [],
            'val_acc': []
        }

        # Early stopping variables
        best_val_loss = float('inf')
        patience_counter = 0

        # Training loop
        for epoch in range(num_epochs):
            # Training phase
            self.train()
            train_loss = 0.0
            train_correct = 0
            train_total = 0

            for batch_X, batch_y in train_loader:
                optimizer.zero_grad()

                outputs = self.forward(batch_X)
                loss = criterion(outputs, batch_y)
                loss.backward()
                optimizer.step()

                train_loss += loss.item()
                _, predicted = torch.max(outputs.data, 1)
                train_total += batch_y.size(0)
                train_correct += (predicted == batch_y).sum().item()

            train_loss /= len(train_loader)
            train_acc = train_correct / train_total

            history['train_loss'].append(train_loss)
            history['train_acc'].append(train_acc)

            # Validation phase
            if X_val is not None:
                self.eval()
                with torch.no_grad():
                    val_outputs = self.forward(X_val)
                    val_loss = criterion(val_outputs, y_val).item()
                    _, val_predicted = torch.max(val_outputs.data, 1)
                    val_acc = (val_predicted == y_val).sum().item() / y_val.size(0)

                history['val_loss'].append(val_loss)
                history['val_acc'].append(val_acc)

                # Early stopping check
                if val_loss < best_val_loss:
                    best_val_loss = val_loss
                    patience_counter = 0
                else:
                    patience_counter += 1

                if verbose and (epoch + 1) % 10 == 0:
                    print(f'Epoch [{epoch+1}/{num_epochs}], '
                          f'Train Loss: {train_loss:.4f}, Train Acc: {train_acc:.4f}, '
                          f'Val Loss: {val_loss:.4f}, Val Acc: {val_acc:.4f}')

                # Early stopping
                if patience_counter >= early_stop_tol:
                    if verbose:
                        print(f'Early stopping at epoch {epoch+1}')
                    break
            else:
                if verbose and (epoch + 1) % 10 == 0:
                    print(f'Epoch [{epoch+1}/{num_epochs}], '
                          f'Train Loss: {train_loss:.4f}, Train Acc: {train_acc:.4f}')

        return history

    def evaluate(self, X: torch.Tensor, y: torch.Tensor) -> Dict[str, float]:
        """
        Evaluate the model on test data.

        Args:
            X (torch.Tensor): Test features
            y (torch.Tensor): Test labels

        Returns:
            Dict[str, float]: Evaluation metrics
        """
        self.eval()
        device = X.device

        with torch.no_grad():
            # Get predictions
            outputs = self.forward(X)
            _, predicted = torch.max(outputs, 1)

            # Convert to numpy for sklearn metrics
            y_true = y.cpu().numpy()
            y_pred = predicted.cpu().numpy()

            # Calculate metrics
            accuracy = accuracy_score(y_true, y_pred)
            precision = precision_score(y_true, y_pred, average='binary', zero_division=0)
            recall = recall_score(y_true, y_pred, average='binary', zero_division=0)
            f1 = f1_score(y_true, y_pred, average='binary', zero_division=0)

            # Calculate loss
            criterion = nn.CrossEntropyLoss()
            loss = criterion(outputs, y).item()

        return {
            'loss': loss,
            'accuracy': accuracy,
            'precision': precision,
            'recall': recall,
            'f1_score': f1
        }


def create_dummy_hidden_states(
    num_samples: int,
    hidden_dim: int = 4096,
    seed: int = 42
) -> Tuple[torch.Tensor, torch.Tensor]:
    """
    Create dummy hidden states for demonstration purposes.

    This function simulates what hidden states from a large language model
    might look like. In a real workshop, these would come from actual model outputs.

    Args:
        num_samples (int): Number of samples to generate
        hidden_dim (int): Dimension of hidden states (typical for large models)
        seed (int): Random seed for reproducibility

    Returns:
        Tuple[torch.Tensor, torch.Tensor]: Features and labels
    """
    torch.manual_seed(seed)
    np.random.seed(seed)

    # Generate random features that loosely simulate hidden states
    features = torch.randn(num_samples, hidden_dim) * 0.1

    # Generate labels with some class imbalance (more valid than invalid)
    labels = torch.randint(0, 2, (num_samples,))

    # Adjust distribution to be more realistic (more valid examples)
    num_invalid = int(num_samples * 0.3)  # 30% invalid
    labels[:num_invalid] = 0  # Invalid
    labels[num_invalid:] = 1  # Valid

    # Shuffle
    perm = torch.randperm(num_samples)
    features = features[perm]
    labels = labels[perm]

    return features, labels


def load_representation_set(
    split: str = 'train',
    device: torch.device = None
) -> Tuple[Dict[str, torch.Tensor], Dict[str, torch.Tensor]]:
    """
    Load pre-computed representation sets for training/testing.

    This function simulates loading hidden states that would be pre-computed
    from Cisco's Foundation-Sec-8B model. In the actual workshop, these would
    be real hidden states computed from the model.

    Args:
        split (str): Either 'train' or 'test'
        device (torch.device): Device to load tensors on

    Returns:
        Tuple containing hidden states dict and labels dict
    """
    if device is None:
        device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')

    if split.lower() == 'train':
        # Generate training data
        valid_features, valid_labels = create_dummy_hidden_states(200, seed=42)
        invalid_features, invalid_labels = create_dummy_hidden_states(200, seed=43)
        # Make sure labels are correct
        valid_labels.fill_(1)
        invalid_labels.fill_(0)

    else:  # test
        # Generate test data
        valid_features, valid_labels = create_dummy_hidden_states(50, seed=84)
        invalid_features, invalid_labels = create_dummy_hidden_states(50, seed=85)
        # Make sure labels are correct
        valid_labels.fill_(1)
        invalid_labels.fill_(0)

    # Move to device
    valid_features = valid_features.to(device)
    valid_labels = valid_labels.to(device)
    invalid_features = invalid_features.to(device)
    invalid_labels = invalid_labels.to(device)

    # Create the expected format
    hidden_states = {
        f'valid_{split.lower()}': valid_features,
        f'invalid_{split.lower()}': invalid_features
    }

    labels = {
        f'valid_{split.lower()}': valid_labels,
        f'invalid_{split.lower()}': invalid_labels
    }

    return hidden_states, labels


# Example usage and testing functions
if __name__ == "__main__":
    # Test the MLP implementation
    print("Testing MLP implementation...")

    # Create dummy data
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    print(f"Using device: {device}")

    # Load dummy hidden states
    hidden_states_train, y_train = load_representation_set('train', device)
    hidden_states_test, y_test = load_representation_set('test', device)

    # Combine training data
    X_train = torch.cat([
        hidden_states_train["valid_train"],
        hidden_states_train["invalid_train"]
    ], dim=0)

    y_train_combined = torch.cat([
        y_train["valid_train"],
        y_train["invalid_train"]
    ], dim=0)

    # Combine test data
    X_test = torch.cat([
        hidden_states_test["valid_test"],
        hidden_states_test["invalid_test"]
    ], dim=0)

    y_test_combined = torch.cat([
        y_test["valid_test"],
        y_test["invalid_test"]
    ], dim=0)

    print(f"Training data shape: {X_train.shape}")
    print(f"Test data shape: {X_test.shape}")

    # Create and train model
    model = MLP(
        d_in=X_train.shape[1],
        n_cls=2,
        hidden_size=[512, 64],
        dropout_p=0.1,
        use_ln=True
    ).to(device)

    print("Training model...")
    history = model.fit(
        X_train, y_train_combined,
        lr=2e-4,
        batch_size=32,
        num_epochs=50,
        eval_ratio=0.1,
        early_stop_tol=10,
        verbose=True
    )

    # Evaluate on test set
    print("\nEvaluating on test set...")
    test_results = model.evaluate(X_test, y_test_combined)

    for metric, value in test_results.items():
        print(f"{metric}: {value:.4f}")

    print("MLP implementation test completed!")