import csv
import json
from math import floor
from pathlib import Path

from pydantic import BaseModel, ConfigDict, Field, field_validator


class Site(BaseModel):
    model_config = ConfigDict(
        extra="forbid", allow_inf_nan=False, str_strip_whitespace=True
    )
    siteId: str = Field(min_length=1)
    name: str = Field(min_length=1)
    city: str = Field(min_length=1)
    energyKwh: float = Field(gt=0)
    renewablePct: float = Field(ge=0, le=100)


class Portfolio(BaseModel):
    sites: list[Site] = Field(min_length=1, max_length=100)

    @field_validator("sites")
    @classmethod
    def unique_sites(cls, sites: list[Site]) -> list[Site]:
        if len({site.siteId for site in sites}) != len(sites):
            raise ValueError("Duplicate site ID")
        return sites


def load_sample() -> Portfolio:
    path = Path(__file__).parent / "data" / "sites.csv"
    with path.open(encoding="utf-8-sig", newline="") as source:
        return Portfolio.model_validate({"sites": list(csv.DictReader(source))})


def score_one(site: Site) -> dict:
    efficiency = max(0.0, 100.0 - site.energyKwh / 10.0)
    # Round nonnegative half scores up, as in the browser's Math.round.
    green = floor(0.4 * efficiency + 0.6 * site.renewablePct + 0.5)
    tier = "A" if green >= 75 else "B" if green >= 50 else "C"
    if site.renewablePct < 40:
        tip = "Increase renewable sourcing"
    elif efficiency < 50:
        tip = "Improve energy efficiency"
    else:
        tip = "On track"
    return {
        **site.model_dump(),
        "efficiency": floor(efficiency + 0.5),
        "greenScore": green,
        "tier": tier,
        "tip": tip,
    }


def score_portfolio(body: Portfolio) -> dict:
    sites = sorted(
        map(score_one, body.sites), key=lambda s: s["greenScore"], reverse=True
    )
    average = floor(sum(s["greenScore"] for s in sites) / len(sites) + 0.5)
    return {
        "sites": sites,
        "summary": {
            "totalSites": len(sites),
            "avgScore": average,
            "best": sites[0],
            "worst": sites[-1],
        },
    }


if __name__ == "__main__":
    print(json.dumps(score_portfolio(load_sample()), indent=2))
