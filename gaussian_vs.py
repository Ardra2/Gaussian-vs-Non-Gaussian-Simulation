
"""
Gaussian vs Non-Gaussian Random Process Simulation
Run in Spyder (or any Python IDE). Shows visual and numeric comparisons.
"""
import numpy as np
import matplotlib.pyplot as plt
from scipy import signal, stats

# ---------------------- PARAMETERS ----------------------
N = 20000          # total samples
plot_samples = 1000 # number of samples to show in time plots
fs = 1.0           # sampling frequency (arbitrary units)

# ---------------------- GENERATE PROCESSES ----------------------
rng = np.random.default_rng(0)  # reproducible

# 1) Gaussian white noise
gauss = rng.normal(loc=0.0, scale=1.0, size=N)

# 2) Laplace (double-exponential) white noise — heavy-tailed
laplace = rng.laplace(loc=0.0, scale=1.0 / np.sqrt(2.0), size=N)
# scale chosen so Laplace has approx same variance as standard normal

# 3) Uniform white noise (bounded)
uniform = rng.uniform(low=-np.sqrt(3), high=np.sqrt(3), size=N)
# uniform chosen to have unit variance

# 4) AR(1) correlated Gaussian: x[n] = a*x[n-1] + w[n]
a = 0.9
w = rng.normal(scale=np.sqrt(1 - a**2), size=N)  # so that stationary variance ~1
ar1 = signal.lfilter([1.0], [1.0, -a], w)

# 5) Mixture: Gaussian plus sparse impulses (outliers)
mixture = gauss.copy()
num_impulses = int(0.005 * N)
idx = rng.choice(N, size=num_impulses, replace=False)
mixture[idx] += rng.normal(loc=0.0, scale=12.0, size=num_impulses)

processes = {
    'Gaussian WN': gauss,
    'Laplace WN': laplace,
    'Uniform WN': uniform,
    'AR(1) Gaussian': ar1,
    'Gaussian + Impulses': mixture,
}

# ---------------------- HELPER FUNCTIONS ----------------------

def sample_stats(x):
    mean = np.mean(x)
    var = np.var(x, ddof=1)
    skew = stats.skew(x)
    kurt = stats.kurtosis(x, fisher=False)  # Pearson kurtosis
    return mean, var, skew, kurt


def plot_time_series(ax, x, title):
    ax.plot(np.arange(plot_samples), x[:plot_samples])
    ax.set_title(title)
    ax.set_xlabel('Sample')
    ax.set_ylabel('Amplitude')


def plot_hist_with_fit(ax, x, title):
    # histogram
    ax.hist(x, bins=80, density=True, alpha=0.6)
    # overlay a normal pdf with sample mean/var
    mu, sigma = np.mean(x), np.std(x, ddof=1)
    xs = np.linspace(np.min(x), np.max(x), 400)
    ax.plot(xs, stats.norm.pdf(xs, mu, sigma), linewidth=2)
    ax.set_title(title + ' — histogram w/ Gaussian fit')


def plot_qq(ax, x, title):
    stats.probplot(x, dist='norm', plot=ax)
    ax.set_title(title + ' — Q-Q vs Normal')
    
    
def plot_autocorr(ax, x, title, maxlags=100):
    x = x - np.mean(x)
    acov = np.correlate(x, x, mode='full')
    acov = acov[acov.size // 2:]
    acov = acov / acov[0]
    lags = np.arange(len(acov))
    # removed use_line_collection for compatibility with newer matplotlib
    ax.stem(lags[:maxlags], acov[:maxlags])
    ax.set_xlabel('Lag')
    ax.set_ylabel('Autocorrelation')
    ax.set_title(title + ' — sample ACF')



def plot_psd(ax, x, title):
    f, Pxx = signal.welch(x, fs=fs, nperseg=1024)
    ax.semilogy(f, Pxx)
    ax.set_xlabel('Frequency')
    ax.set_ylabel('PSD')
    ax.set_title(title + ' — Welch PSD')

# ---------------------- MAIN PLOTTING & STATS ----------------------

for name, x in processes.items():
    mean, var, skew, kurt = sample_stats(x)
    print(f"Process: {name}")
    print(f"  Mean = {mean:.4f}, Var = {var:.4f}, Skew = {skew:.4f}, Kurtosis = {kurt:.4f}")
    print('-' * 60)

    # Create a 2x3 grid of plots per process
    fig, axes = plt.subplots(2, 3, figsize=(14, 7))
    axes = axes.ravel()

    plot_time_series(axes[0], x, name)
    plot_hist_with_fit(axes[1], x, name)
    plot_qq(axes[2], x, name)
    plot_autocorr(axes[3], x, name, maxlags=100)
    plot_psd(axes[4], x, name)

    # leave last subplot empty for notes
    axes[5].axis('off')
    axes[5].text(0.1, 0.5,
                 f"Stat summary:\nMean={mean:.3f}\nVar={var:.3f}\nSkew={skew:.3f}\nKurt={kurt:.3f}",
                 fontsize=12)

    plt.tight_layout()
    plt.show()

print("All done. Inspect plots and printed statistics to compare Gaussian vs non-Gaussian processes.")


