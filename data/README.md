# Data

All inputs are public. Download them and save them in `data/raw/` under these names:

| File | Source | What it contains |
|---|---|---|
| `oecd_subsidy.csv` | OECD R&D Tax Incentives database | Government support for business R&D, incl. `RDTAX` (treatment) |
| `oecd_patents.csv` | OECD Patents by technology | Patent applications by authority and domain (EPO `6F0`, ICT) |
| `oecd_msti.csv` | OECD Main Science and Technology Indicators | BERD as % of GDP (`MEASURE = B`, `UNIT_MEASURE = PT_B1GQ`) |
| `oecd_broadband.csv` | OECD Broadband statistics | Fixed broadband subscriptions per 100 inhabitants |
| `worldbank_gdp_per_capita.csv` | World Bank WDI, `NY.GDP.PCAP.KD` | GDP per capita (constant USD) |
| `worldbank_population.csv` | World Bank WDI, `SP.POP.TOTL` | Total population |

OECD files are the SDMX CSV exports from the OECD Data Explorer (columns such as `REF_AREA`, `TIME_PERIOD`, `OBS_VALUE`).
World Bank files are the standard CSV downloads, with 4 header rows that the code skips.

**Study window:** 2015–2020, the overlap between genuine RDTAX coverage (from 2015) and EPO patent data (to 2020).
