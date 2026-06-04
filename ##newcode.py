##newcode
import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path

# ── Load the three risk results ──────────────────────────────────────────
base = Path("C:/FIAT_course_2026/1_FIAT_model/Results")

scenarios = {
    'FFE = 0.0 m': base / 'Beira_FFE_00' / 'risk_run_ffe_00_20260603152313',
    'FFE = 0.2 m': base / 'Beira_centroid' / 'risk_20260602092506',
    'FFE = 0.5 m': base / 'Beira_FFE_05' / 'beira_ffe_05_risk_20260603210752',
}

colors = ['#C0392B', '#E67E22', '#1A7A8A']

# ── Load CSVs ────────────────────────────────────────────────────────────
dfs = {}
for label, path in scenarios.items():
    csv_file = list(path.glob('*_results.csv'))[0]
    dfs[label] = pd.read_csv(csv_file)

# ── Plot histogram ───────────────────────────────────────────────────────
fig, ax = plt.subplots(figsize=(10, 5))

for (label, df), color in zip(dfs.items(), colors):
    ead_values = df[df['EAD'] > 0]['EAD']
    ax.hist(ead_values, bins=50, alpha=0.6, label=f"{label} (n={len(ead_values):,})", color=color)

ax.set_xlabel('Expected Annual Damage (USD)', fontsize=12)
ax.set_ylabel('Number of Buildings', fontsize=12)
ax.set_title('EAD Distribution by FFE Threshold – Beira, Mozambique', fontsize=13)
ax.legend()
plt.tight_layout()
plt.savefig('ead_distribution_comparison.png', dpi=150)
plt.show()