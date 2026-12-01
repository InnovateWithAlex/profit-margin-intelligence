"""Synthetic single-product contribution model; Decimal throughout."""
from decimal import Decimal, ROUND_CEILING
from pathlib import Path
import csv
from typing import Annotated
from pydantic import BaseModel, Field, ConfigDict
Money = Annotated[Decimal, Field(ge=0, le=100000000, max_digits=11, decimal_places=2, allow_inf_nan=False)]
UnitMoney = Annotated[Decimal, Field(ge=0, le=10000, max_digits=7, decimal_places=2, allow_inf_nan=False)]
class Scenario(BaseModel):
    model_config = ConfigDict(extra='forbid')
    price: UnitMoney
    volume: Annotated[int, Field(strict=True, ge=0, le=1000000)]
    variable_cost: UnitMoney
    fixed_cost: Money

def financials(s: Scenario):
    unit = s.price - s.variable_cost
    revenue = s.price * s.volume
    variable = s.variable_cost * s.volume
    contribution = unit * s.volume
    profit = contribution - s.fixed_cost
    return dict(revenue=revenue, variable=variable, contribution=contribution,
                profit=profit, unit_contribution=unit, fixed=s.fixed_cost,
                margin=None if revenue == 0 else profit / revenue * 100)

with (Path(__file__).resolve().parents[1]/'data/baseline.csv').open(newline='') as f:
    row = next(csv.DictReader(f)); row['volume'] = int(row['volume']); BASE = Scenario(**row)

def calculate(s: Scenario):
    base = financials(BASE); active = financials(s)
    target = base['profit']; unit = active['unit_contribution']
    # Nonnegative costs and positive target mean <=0 unit contribution is infeasible.
    required = None if unit <= 0 else int(((target+s.fixed_cost)/unit).to_integral_value(rounding=ROUND_CEILING))
    return dict(baseline=base, active=active, assumptions=s.model_dump(mode='json'),
                required_volume=required, additional_units=None if required is None else max(0, required-s.volume),
                volume_change_pct=None if required is None else Decimal(required-BASE.volume)/BASE.volume*100,
                target_profit=target)
