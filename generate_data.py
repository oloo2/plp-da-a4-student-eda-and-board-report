import numpy as np
import pandas as pd


def generate_student_performance(output_path: str = "student_performance.csv") -> pd.DataFrame:
    """Generate the synthetic student performance dataset (seed=55, n=1200)."""
    rng = np.random.default_rng(55)
    n = 1200

    students = pd.DataFrame({
        "student_id": range(1, n + 1),
        "county": rng.choice(["Nairobi", "Kisumu", "Nakuru", "Mombasa", "Nyeri", "Turkana"], n),
        "school_type": rng.choice(["Public", "Private"], n, p=[0.75, 0.25]),
        "gender": rng.choice(["F", "M"], n),
        "attendance_rate": rng.beta(8, 2, n).round(2),
        "study_hours": rng.gamma(2.5, 2.0, n).round(1),
    })

    base = (
        35
        + 30 * students["attendance_rate"]
        + 2.2 * students["study_hours"]
        + np.where(students["school_type"] == "Private", 6, 0)
    )

    students["math"] = (base + rng.normal(0, 8, n)).clip(0, 100).round(0)
    students["english"] = (base + rng.normal(3, 7, n)).clip(0, 100).round(0)
    students["science"] = (base + rng.normal(-2, 9, n)).clip(0, 100).round(0)

    students.to_csv(output_path, index=False)
    return students


def generate_duka_sales(output_path: str = "duka_sales.csv") -> pd.DataFrame:
    """Generate the synthetic Duka Electronics sales dataset (seed=2026, n=1000)."""
    rng = np.random.default_rng(2026)
    n = 1000

    branches = ["Nairobi", "Mombasa", "Kisumu", "Nakuru", "Eldoret"]
    products = ["Laptop", "Smartphone", "Tablet", "Headphones", "Monitor"]
    prices = {
        "Laptop": 65000,
        "Smartphone": 32000,
        "Tablet": 28000,
        "Headphones": 5500,
        "Monitor": 22000,
    }
    channels = ["In-Store", "Online", "Phone Order"]
    tiers = ["Standard", "Premium", "Corporate"]

    prods = rng.choice(products, n, p=[0.20, 0.30, 0.22, 0.16, 0.12])
    qtys = rng.integers(1, 5, n)
    dates = pd.to_datetime("2026-01-01") + pd.to_timedelta(rng.integers(0, 180, n), unit="D")

    duka = pd.DataFrame({
        "order_id": [f"ORD{1000 + i}" for i in range(n)],
        "order_date": dates,
        "branch": rng.choice(branches, n, p=[0.37, 0.19, 0.16, 0.16, 0.12]),
        "product": prods,
        "channel": rng.choice(channels, n, p=[0.58, 0.32, 0.10]),
        "customer_tier": rng.choice(tiers, n, p=[0.60, 0.25, 0.15]),
        "quantity": qtys,
        "unit_price": [prices[p] for p in prods],
    })
    duka["revenue"] = duka["quantity"] * duka["unit_price"]

    duka.to_csv(output_path, index=False)
    return duka


def generate_all() -> None:
    """Regenerate both datasets into the current working directory."""
    students = generate_student_performance("student_performance.csv")
    duka = generate_duka_sales("duka_sales.csv")
    print(f"Generated student_performance.csv: {students.shape}")
    print(f"Generated duka_sales.csv: {duka.shape}")


if __name__ == "__main__":
    generate_all()
