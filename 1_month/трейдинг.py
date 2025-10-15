import numpy as np
import yfinance as yf
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler
from sklearn.ensemble import GradientBoostingClassifier
import matplotlib.pyplot as plt
import pandas as pd
import time

# === Индикаторы ===

def calculate_rsi(series, period=14):
    delta = series.diff()
    gain = delta.where(delta > 0, 0)
    loss = -delta.where(delta < 0, 0)
    avg_gain = gain.rolling(window=period).mean()
    avg_loss = loss.rolling(window=period).mean()
    rs = avg_gain / avg_loss
    rsi = 100 - (100 / (1 + rs))
    return rsi

def calculate_macd(series):
    ema12 = series.ewm(span=12, adjust=False).mean()
    ema26 = series.ewm(span=26, adjust=False).mean()
    return ema12 - ema26

def calculate_stochastic(data):
    low_min = data['Low'].rolling(window=14).min()
    high_max = data['High'].rolling(window=14).max()
    return 100 * (data['Close'] - low_min) / (high_max - low_min)

def calculate_bollinger_bands(series, window=20, num_std=2):
    ma = series.rolling(window=window).mean()
    std = series.rolling(window=window).std()
    return ma + num_std * std, ma - num_std * std

def add_technical_indicators(df):
    df['SMA_5'] = df['Close'].rolling(window=5).mean()
    df['SMA_10'] = df['Close'].rolling(window=10).mean()
    df['RSI'] = calculate_rsi(df['Close'])
    df['MACD'] = calculate_macd(df['Close'])
    df['Stoch'] = calculate_stochastic(df)
    df['Upper_BB'], df['Lower_BB'] = calculate_bollinger_bands(df['Close'])
    df.dropna(inplace=True)
    return df

def create_dataset(data, look_back=5):
    X, y, durations = [], [], []
    for i in range(len(data) - look_back - 5):
        X.append(data[i:i + look_back].values)
        future = data['Close'].iloc[i + look_back:i + look_back + 5].values
        trend = future[-1] - future[0]
        y.append(1 if trend > 0 else 0)
        duration = np.argmax(future > future[0]) + 1 if trend > 0 else np.argmax(future < future[0]) + 1
        durations.append(duration if duration > 0 else 5)
    return np.array(X), np.array(y), np.array(durations)

# === Основной цикл ===

while True:
    ticker = input("Введите тикер акции (например, AAPL): ").upper()
    
    try:
        data = yf.download(ticker, period="6mo", interval="1d")
    except Exception as e:
        print(f"❌ Ошибка при загрузке данных: {e}")
        continue

    if data.empty or len(data) < 30:
        print("❌ Недостаточно данных для анализа. Повторите ввод.")
        continue

    try:
        data = add_technical_indicators(data)
        features = ['Close', 'SMA_5', 'SMA_10', 'RSI', 'MACD', 'Stoch', 'Upper_BB', 'Lower_BB']
        scaled = MinMaxScaler().fit_transform(data[features])
        df_scaled = pd.DataFrame(scaled, columns=features)

        X, y, durations = create_dataset(df_scaled, look_back=5)
        if len(X) == 0:
            print("❌ Недостаточно данных после обработки.")
            continue

        X_train, X_test, y_train, y_test, dur_train, dur_test = train_test_split(X, y, durations, test_size=0.2, random_state=42)

        model = GradientBoostingClassifier()
        model.fit(X_train.reshape(X_train.shape[0], -1), y_train)

        acc = model.score(X_test.reshape(X_test.shape[0], -1), y_test)
        print(f"✅ Точность модели: {acc * 100:.2f}%")

        last_seq = X[-1].reshape(1, -1)
        pred = model.predict(last_seq)[0]

        trend_text = "📈 Ожидается рост" if pred == 1 else "📉 Ожидается падение"
        pred_duration = int(np.mean(durations[y == pred]))  # средняя длительность тренда
        print(f"{trend_text} примерно на {pred_duration} дней.")

        plt.plot(data['Close'], label='Цена закрытия')
        plt.title(f"{ticker} — Цена закрытия")
        plt.legend()
        plt.grid()
        plt.show()

    except Exception as e:
        print(f"❌ Ошибка анализа: {e}")

    again = input("\nХотите снова ввести тикер? (y/n): ").lower()
    if again != 'y':
        break
