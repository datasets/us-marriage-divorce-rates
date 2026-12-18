# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv
n={r['year']:r for r in csv.DictReader(open('data/us-marriage-divorce-national.csv'))}
print({y:(n[y]['marriages'], n[y]['marriage_rate'], n[y]['divorce_rate'], n[y]['divorce_population']) for y in ('2000','2020','2024')})
s=[r for r in csv.DictReader(open('data/us-marriage-divorce-states.csv')) if r['year'] in ('1990','2024') and r['state'] in ('Nevada','Utah','Hawaii')]
print(s)
PY
```

Expected: marriage rate 8.2 (2000), 5.1 (2020), 6.3 (2024): -23% ("a quarter"); divorce rate 4.0 -> 2.3: -42.5% ("more than 40%"). Marriages 2,315,000 (2000), 2,128,446 (2024); population 281.4m -> 340.1m (+21%, "a fifth larger"). Divorce reporting population 2024: 284.4m ("about 285 million"). Nevada 24.8 (2024), 99 (1990); Utah 13.4, Hawaii 12.4 (2024). National 6.3 x 4 = 25.2 ~ Nevada ("four times").
