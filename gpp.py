"""
Advanced gold-price prediction pipeline (LSTM)
Requirements:
    pip install numpy pandas matplotlib scikit-learn tensorflow ta
Usage:
    - Place CSV with columns Date,Open,High,Low,Close,Volume (e.g., 'gold.csv') in same folder
    - Run: python gold_predict_lstm.py
"""

import os
import math
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import MinMaxScaler, StandardScaler
from sklearn.metrics import mean_squared_error, mean_absolute_percentage_error
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Dropout, Bidirectional
from tensorflow.keras.callbacks import ModelCheckpoint, EarlyStopping
import ta   # technical analysis indicators

# ---------------------------
# 1) Load & basic preprocess
# ---------------------------
def load_data(path='gold.csv', date_col='Date'):
    df = pd.read_csv(path)
    df[date_col] = pd.to_datetime(df[date_col])
    df.sort_values(date_col, inplace=True)
    df.reset_index(drop=True, inplace=True)
    return df

# ---------------------------
# 2) Feature engineering
# ---------------------------
def add_technical_indicators(df):
    # Ensure typical columns exist: Open, High, Low, Close, Volume
    df['SMA_10'] = df['Close'].rolling(window=10, min_periods=1).mean()
    df['SMA_50'] = df['Close'].rolling(window=50, min_periods=1).mean()
    df['EMA_20'] = df['Close'].ewm(span=20, adjust=False).mean()
    # RSI from ta library
    df['RSI_14'] = ta.momentum.rsi(df['Close'], window=14, fillna=True)
    # MACD
    macd = ta.trend.MACD(df['Close'], window_slow=26, window_fast=12, window_sign=9, fillna=True)
    df['MACD'] = macd.macd()
    df['MACD_SIGNAL'] = macd.macd_signal()
    # ATR (volatility)
    df['ATR_14'] = ta.volatility.average_true_range(df['High'], df['Low'], df['Close'], window=14, fillna=True)
    # Returns & log returns
    df['Return'] = df['Close'].pct_change().fillna(0)
    df['LogRet'] = np.log1p(df['Return'])
    # Price range
    df['HL_range'] = (df['High'] - df['Low']) / df['Close']
    df.fillna(method='bfill', inplace=True)
    return df

# ---------------------------
# 3) Prepare windows for LSTM
# ---------------------------
def create_sequences(df_features, target_col='Close', window_size=60, forecast_horizon=1):
    """
    Returns: X: (n_samples, window_size, n_features), y: (n_samples,)
    forecast_horizon: how many days ahead to predict (1 -> next day)
    """
    data = df_features.values
    feature_count = data.shape[1]
    close_idx = list(df_features.columns).index(target_col)
    X, y = [], []
    for i in range(window_size, len(data) - forecast_horizon + 1):
        X.append(data[i - window_size:i, :])
        y.append(data[i + forecast_horizon - 1, close_idx])
    X = np.array(X)
    y = np.array(y)
    return X, y

# ---------------------------
# 4) Build model
# ---------------------------
def build_lstm_model(input_shape, units=128, dropout=0.2, bidirectional=False):
    model = Sequential()
    if bidirectional:
        model.add(Bidirectional(LSTM(units, return_sequences=False), input_shape=input_shape))
    else:
        model.add(LSTM(units, input_shape=input_shape))
    model.add(Dropout(dropout))
    model.add(Dense(64, activation='relu'))
    model.add(Dense(1))
    model.compile(optimizer='adam', loss='mse', metrics=['mae'])
    return model

# ---------------------------
# 5) Full pipeline
# ---------------------------
def run_pipeline(csv_path='gold.csv',
                 date_col='Date',
                 window_size=60,
                 forecast_horizon=1,
                 test_size_days=365,
                 val_size_days=180,
                 epochs=50,
                 batch_size=32,
                 model_path='gold_lstm.h5',
                 bidirectional=False):
    df = load_data(csv_path, date_col)
    df = add_technical_indicators(df)

    # Choose features (you can add/remove)
    feature_cols = ['Close', 'SMA_10', 'SMA_50', 'EMA_20', 'RSI_14', 'MACD', 'MACD_SIGNAL', 'ATR_14', 'LogRet', 'HL_range']
    df_features = df[[date_col] + feature_cols].copy()
    df_features.set_index(date_col, inplace=True)

    # Scaling - use MinMax for Close and Standard for other features optionally
    scaler = MinMaxScaler()
    df_scaled = pd.DataFrame(scaler.fit_transform(df_features), index=df_features.index, columns=df_features.columns)

    # Sequence creation
    X, y = create_sequences(df_scaled, target_col='Close', window_size=window_size, forecast_horizon=forecast_horizon)

    # Train/val/test split by time (important for time series)
    total = len(X)
    test_size = min(test_size_days, total // 10)  # fallback
    val_size = min(val_size_days, total // 5)
    train_end = total - test_size - val_size
    if train_end <= 0:
        raise ValueError("Not enough data for given test/val sizes. Reduce them or provide more data.")

    X_train, y_train = X[:train_end], y[:train_end]
    X_val, y_val = X[train_end:train_end+val_size], y[train_end:train_end+val_size]
    X_test, y_test = X[train_end+val_size:], y[train_end+val_size:]

    # Build model
    model = build_lstm_model(input_shape=(X_train.shape[1], X_train.shape[2]), units=128, dropout=0.2, bidirectional=bidirectional)

    # Callbacks
    checkpoint = ModelCheckpoint(model_path, monitor='val_loss', save_best_only=True, verbose=1)
    early = EarlyStopping(monitor='val_loss', patience=8, restore_best_weights=True, verbose=1)

    # Train
    history = model.fit(
        X_train, y_train,
        validation_data=(X_val, y_val),
        epochs=epochs,
        batch_size=batch_size,
        callbacks=[checkpoint, early],
        verbose=2
    )

    # Evaluate on test
    preds = model.predict(X_test).flatten()
    # Inverse scale predictions & test target to original scale for Close
    # We scaled all features together; to invert only Close, we reconstruct arrays.
    def invert_close(scaled_close_values):
        dummy = np.zeros((len(scaled_close_values), df_scaled.shape[1]))
        # find index of Close
        close_idx = df_scaled.columns.get_loc('Close')
        dummy[:, close_idx] = scaled_close_values
        inv = scaler.inverse_transform(dummy)[:, close_idx]
        return inv

    preds_inv = invert_close(preds)
    y_test_inv = invert_close(y_test)

    rmse = math.sqrt(mean_squared_error(y_test_inv, preds_inv))
    mape = mean_absolute_percentage_error(y_test_inv, preds_inv)

    print(f"Test RMSE: {rmse:.4f}")
    print(f"Test MAPE: {mape*100:.2f}%")

    # Plot
    test_index = df_scaled.index[-len(y_test_inv):]
    plt.figure(figsize=(12,5))
    plt.plot(test_index, y_test_inv, label='Actual Close')
    plt.plot(test_index, preds_inv, label='Predicted Close')
    plt.title('Gold Price: Actual vs Predicted')
    plt.xlabel('Date')
    plt.ylabel('Price')
    plt.legend()
    plt.tight_layout()
    plt.show()

    # Return objects for further use
    return {
        'model': model,
        'scaler': scaler,
        'history': history,
        'preds_inv': preds_inv,
        'y_test_inv': y_test_inv,
        'test_index': test_index,
        'rmse': rmse,
        'mape': mape
    }


# ---------------------------
# 6) Run if script executed
# ---------------------------
if __name__ == "__main__":
    # Update the path if your CSV filename is different
    results = run_pipeline(csv_path='gold.csv',
                           window_size=60,
                           forecast_horizon=1,
                           test_size_days=365,
                           val_size_days=180,
                           epochs=50,
                           batch_size=32,
                           model_path='gold_lstm_best.h5',
                           bidirectional=True)

    print("Done. Model saved to gold_lstm_best.h5 (if training completed).")
