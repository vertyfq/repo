"""
Realweb Camp Analytics — анализ датасета интернет-компании.
Ожидаемые колонки (подставьте свои по фактическому CSV):
  - канал/источник (medium или channel), доход (revenue/income),
  - дата транзакции, promo_activated, конверсия (transaction/order).
"""
from pathlib import Path

import pandas as pd

try:
    from scipy import stats
except ImportError:
    stats = None

DATA_PATH = Path(__file__).parent / "Realweb summer_camp_data.csv"


def load_data(path: Path) -> pd.DataFrame:
    """Загружает CSV в DataFrame."""
    if not path.exists():
        print(
            f"Файл {path} не найден. "
            "Скачайте Realweb summer_camp_data.csv из репозитория задания."
        )
        return pd.DataFrame()
    df = pd.read_csv(path)
    df.columns = df.columns.str.strip().str.lower()
    return df


def main() -> None:
    df = load_data(DATA_PATH)
    if df.empty:
        return

    # Приводим даты, если есть колонка даты
    date_cols = [c for c in df.columns if "date" in c or "day" in c or "time" in c]
    for col in date_cols:
        try:
            df[col] = pd.to_datetime(df[col], errors="coerce")
        except Exception:
            pass

    print("Размер датасета:", df.shape)
    print("Колонки:", list(df.columns))
    print()

    # a) Канал с максимальным доходом
    rev_col = next((c for c in df.columns if "revenue" in c or "income" in c or "sales" in c), None)
    ch_col = next((c for c in df.columns if "medium" in c or "channel" in c or "source" in c), None)
    if rev_col and ch_col:
        by_channel = df.groupby(ch_col)[rev_col].sum()
        top = by_channel.idxmax()
        print(f"a) Больше всего дохода за всё время: канал '{top}' — {by_channel[top]:.2f}")
    else:
        print("a) Укажите колонки дохода и канала в коде под ваш датасет.")

    # b) Средний чек до/после ковида, с промокодом и без
    # Предположение: есть дата и флаг covid (или дата до 2020-03 = до ограничений)
    amount_col = next((c for c in df.columns if "amount" in c or "revenue" in c or "price" in c), None)
    promo_col = next((c for c in df.columns if "promo" in c), None)
    if amount_col:
        df["_covid_period"] = False
        if df[date_cols[0]].dtype == "datetime64[ns]":
            df.loc[df[date_cols[0]] >= "2020-03-01", "_covid_period"] = True
        after = df[df["_covid_period"]][amount_col].mean()
        before = df[~df["_covid_period"]][amount_col].mean()
        print(f"\nb) Средний чек до ограничений: {before:.2f}, после: {after:.2f}")
        if promo_col:
            for val in df[promo_col].dropna().unique()[:2]:
                sub = df[df[promo_col] == val]
                print(f"   Средний чек (promo_activated={val}): {sub[amount_col].mean():.2f}")

    # c) CR выходные vs будние (95%)
    # CR = конверсия в транзакцию. Нужны колонки с визитами/сессиями и транзакциями или бинарный target.
    print("\nc) Проверка CR выходные vs будние (95%):")
    if date_cols and "weekday" not in df.columns:
        df["_weekday"] = pd.to_datetime(df[date_cols[0]], errors="coerce").dt.dayofweek
    if "_weekday" in df.columns:
        df["_weekend"] = df["_weekday"] >= 5
        # Упрощённо: если есть бинарный target (например, совершена покупка)
        target = next((c for c in df.columns if "order" in c or "purchase" in c or "conversion" in c), None)
        if target:
            cr_weekend = df[df["_weekend"]][target].mean()
            cr_work = df[~df["_weekend"]][target].mean()
            n_we, n_w = int(df["_weekend"].sum()), int((~df["_weekend"]).sum())
            if stats and n_we > 10 and n_w > 10:
                conv_we = int((df["_weekend"] & (df[target] == 1)).sum())
                conv_w = int((~df["_weekend"] & (df[target] == 1)).sum())
                table = [[conv_we, n_we - conv_we], [conv_w, n_w - conv_w]]
                _, p, *_ = stats.chi2_contingency(table)
                print(f"   CR выходные: {cr_weekend:.4f}, будние: {cr_work:.4f}; p-value: {p:.4f}")
                print("   Вывод: CR значимо отличается на 95%" if p < 0.05 else "   Вывод: нельзя с уверенностью сказать, что CR отличается.")
        else:
            print("   Нужна колонка с целевым действием (транзакция/конверсия) для расчёта CR.")

    # d) Прогноз дохода с medium=cpc на полгода
    print(
        "\nd) Прогноз дохода с medium=cpc на 6 месяцев: "
        "временной ряд по неделям/месяцам по доходу с cpc; "
        "модель (ARIMA/Prophet/регрессия по тренду и сезону); "
        "доп. данные: история по годам, маркетинговые планы, конкуренция."
    )

    # e) Доп. выводы
    print("\ne) Доп. выводы: см. описание датасета выше и при необходимости постройте графики по каналам и времени.")


if __name__ == "__main__":
    main()
