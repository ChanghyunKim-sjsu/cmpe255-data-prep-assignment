"""Re-check claims made by the Colab agent. Run make_agent_inputs.py first."""
import os, numpy as np, pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', '')
a = pd.read_csv(D + 'airbnb_for_agent.csv')
f = a[(a.price > 0) & (a.price <= 1000)].copy()
print('removed: zero', (a.price <= 0).sum(), '| >1000', (a.price > 1000).sum(), '| z>3 cut-off price', round(a.price.mean() + 3 * a.price.std()))
print('min_nights>365 still in filtered data:', (f.minimum_nights > 365).sum())
f['reviews_per_month'] = f.reviews_per_month.fillna(0)
X = StandardScaler().fit_transform(f[['latitude','longitude','minimum_nights','number_of_reviews','reviews_per_month','availability_365']])
for k in range(2, 8):
    lab = KMeans(k, random_state=42, n_init=10).fit_predict(X)
    print('k', k, 'silhouette', round(silhouette_score(X, lab, sample_size=6000, random_state=42), 3))
p = pd.read_csv(D + 'power_hourly_for_agent.csv', index_col=0, parse_dates=True)
s = p.Global_active_power
z = (s - s.mean()) / s.std()
print('hourly z>3 high', (z > 3).sum(), 'low', (z < -3).sum())
d = s.resample('D').mean(); n = s.resample('D').count(); dz = (d - d.mean()) / d.std()
print('flagged days (hours observed):', [(str(i.date()), int(n[i])) for i in d[dz.abs() > 3].index])
# same four methods as the agent, but with contiguous gaps
obs = s.dropna(); rng = np.random.default_rng(42)
season = s.groupby([s.index.dayofweek, s.index.hour]).transform('mean')
for L in [1, 6, 24, 72]:
    E = {'ffill': [], 'linear': [], 'seasonal mean': []}; t = 0
    while t < 200:
        i = rng.integers(200, len(s) - L - 200); w = s.iloc[i-48:i+L+48]
        if w.isna().any(): continue
        truth = w.iloc[48:48+L]; h = w.copy(); h.iloc[48:48+L] = np.nan
        for name, out in [('ffill', h.ffill()), ('linear', h.interpolate()), ('seasonal mean', h.fillna(season.loc[h.index]))]:
            E[name].append((out.iloc[48:48+L] - truth).abs().mean())
        t += 1
    print('gap', L, {k: round(float(np.mean(v)), 3) for k, v in E.items()})
g = s.isna(); runs = g.groupby((g != g.shift()).cumsum()).sum(); runs = runs[runs > 0]
print('missing hours', int(g.sum()), '| in gaps >=6h', int(runs[runs >= 6].sum()))
