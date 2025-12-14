% Homework Exercise 4 - FFT and Half-Power Method Analysis
% Time column = A, Voltage column = B

clc; clear; close all;

%% Load Data
data = readmatrix('3.xlsx');   % <-- use 3.xlsx (resave your file in xlsx format)
t = data(:,1);                 % Time [s]
x = data(:,2);                 % Voltage signal

%% Sampling Information
dt = t(2) - t(1);    % Time step
Fs = 1/dt;           % Sampling frequency [Hz]
N = length(x);       % Number of samples

%% FFT
X = fft(x);
f = (0:N-1)*(Fs/N);  % Frequency vector
P = abs(X)/N;        % Amplitude spectrum

% Use only first half (positive frequencies)
halfRange = 1:floor(N/2);
f = f(halfRange);
P = 2*P(halfRange);

%% Plot FFT Spectrum
figure;
plot(f, P, 'b', 'LineWidth', 1.5);
xlabel('Frequency (Hz)'); ylabel('Amplitude');
title('FFT Spectrum of Vibration Signal');
grid on; hold on;

%% Find Natural Frequencies (first up to 5 peaks)
[peaks, locs] = findpeaks(P, f, 'MinPeakProminence', max(P)*0.05);
num_modes = min(5, length(locs));   % use however many peaks exist (max 5)
nat_freqs = locs(1:num_modes);
disp('Natural Frequencies (Hz):');
disp(nat_freqs);

%% Half-Power Method for Damping Ratio + Plotting
zeta = zeros(1,num_modes);  % damping ratios
colors = lines(num_modes);  % distinct colors

for i = 1:num_modes
    fn = nat_freqs(i);     % natural frequency
    fn_amp = peaks(i);     % peak amplitude
    half_power = fn_amp/sqrt(2);

    % Find peak index
    [~, idx_peak] = min(abs(f - fn));

    % Find left and right crossing points
    left_idx = find(P(1:idx_peak) <= half_power, 1, 'last');
    right_idx = find(P(idx_peak:end) <= half_power, 1, 'first') + idx_peak - 1;

    if ~isempty(left_idx) && ~isempty(right_idx)
        f1 = f(left_idx);
        f2 = f(right_idx);
        BW = f2 - f1;       % Bandwidth at half-power
        zeta(i) = BW / (2*fn);

        % --- Plotting markers ---
        plot(fn, fn_amp, 'o', 'Color', colors(i,:), 'MarkerFaceColor', colors(i,:), ...
            'DisplayName', sprintf('f_n%d = %.2f Hz', i, fn));
        plot([f1 f2], [half_power half_power], '--', 'Color', colors(i,:), 'LineWidth', 1.2);
        plot([f1 f2], [P(left_idx) P(right_idx)], 's', 'Color', colors(i,:), 'MarkerFaceColor', colors(i,:));
    else
        zeta(i) = NaN; % If half-power points not found
    end
end

legend show;
disp('Damping Ratios for detected modes:');
disp(zeta);
