 Gaussian vs Non-Gaussian Random Process Simulation

Project Overview

This project demonstrates the generation, simulation, and analysis of different random processes, with a focus on comparing Gaussian and non-Gaussian signals. The goal is to help students and researchers visualize how statistical properties such as histograms, Q-Q plots, autocorrelation, and power spectral density (PSD) differ between Gaussian and non-Gaussian processes.

The simulation is implemented entirely in Python, using `NumPy`, `SciPy`, and `Matplotlib`, and can be executed directly in Spyder (Anaconda) or any Python IDE.

Objectives

The project aims to:

* Generate multiple types of random processes
* Compare Gaussian and non-Gaussian distributions
* Analyze each signal using:

  * Time-domain plots
  * Histogram + Gaussian fit
  * Q-Q plot (normality test visual)
  * Autocorrelation function (ACF)
  * Power spectral density (PSD) using Welch’s method
* Compute summary statistics including:

  * Mean
  * Variance
  * Skewness
  * Kurtosis

These results help clearly distinguish between Gaussian and heavy-tailed or uniformly-distributed signals.

Random Processes Included

The code simulates five types of processes:

1. Gaussian White Noise

* Zero-mean
* Unit variance
* Perfectly Gaussian
* Used as the reference model

2. Laplace (Double Exponential) Noise

* Heavy-tailed
* Larger kurtosis than Gaussian
* A classic non-Gaussian reference

3. Uniform White Noise

* Bounded distribution
* Lower kurtosis than Gaussian
* Flat histogram

4. AR(1) Correlated Gaussian Process

* Gaussian distribution
* Correlated, unlike white noise
* Shows exponential autocorrelation decay

5. Gaussian + Impulses (Non-Gaussian Heavy-Tailed Model)

* Mostly Gaussian
* Occasional high-amplitude outliers
* Very high kurtosis
* Shows strong deviation in Q-Q plot

This is commonly used to model impulsive noise environments in communication channels.

Summary

Gaussian Process

A process where any set of samples follows a multivariate Gaussian distribution.
Characteristics:

* Bell-shaped histogram
* Straight-line Q-Q plot
* Kurtosis ≈ 3
* No outliers in time domain

Non-Gaussian Process

Deviates from Gaussian behavior:

* May be bounded (Uniform)
* May be heavy-tailed (Laplace, Impulsive)
* Kurtosis < 3 or >> 3
* Q-Q plot curves or jumps
* Histogram shape differs significantly

Autocorrelation

* White noise → autocorrelation almost zero after lag 0
* AR(1) → decays exponentially
* Impulsive noise → random spikes but still uncorrelated

Power Spectral Density (PSD)

* White noise → flat PSD
* AR(1) → low-pass shaped PSD



What You will Observe

Gaussian Noise

* Smooth bell-shaped histogram
* Straight Q-Q line
* Kurtosis close to 3
* PSD flat
* ACF ~ 0 after lag 0

Laplace Noise

* Higher peak & heavier tails
* Q-Q plot shows curve in tails
* Kurtosis > 3

Uniform Noise

* Rectangular histogram
* Q-Q plot shows S-shaped curve
* Kurtosis < 3

AR(1) Process

* Autocorrelation does NOT drop immediately
* PSD shows low-pass behavior

Impulsive Mixture

* Sharp spikes in time domain
* Histogram extremely peaked
* Q-Q plot jumps at tail points
* Kurtosis extremely high (50–300+)
* Strong deviation from Gaussian

Key Results

The simulations clearly demonstrate:

| Process             | Gaussian? | Kurtosis  | ACF Behavior      | PSD Shape      |
| ------------------- | --------- | --------  | ----------------- | -------------- |
| Gaussian            | Yes       | ≈ 3       | Flat except lag 0 | Flat           |
| Laplace             | No        | > 3       | Flat              | Flat           |
| Uniform             | No        | < 3       | Flat              | Flat           |
| AR(1) Gaussian      | Yes       | ≈ 3       | Exponential decay | Low-pass       |
| Gaussian + Impulses | No        | >> 3      | Flat              | Flat but noisy |

