data = readmatrix('3.csv');   % load CSV file
t = data(:,1);                 % first column = time (s)
x = data(:,2);                 % second column = amplitude
[peaks, locs] = findpeaks(x, t);
T = mean(diff(locs));   % average time period
fn = 1 / T;             % natural frequency (Hz)
wn = 2*pi*fn;           % natural frequency (rad/s)
delta = mean(log(peaks(1:end-1) ./ peaks(2:end)));
zeta = delta / sqrt((2*pi)^2 + delta^2);
Ts = 4 / (zeta * wn);
fid = fopen('results.tex','w');
fprintf(fid, '\\begin{table}[h!]\n');
fprintf(fid, '\\centering\n');
fprintf(fid, '\\begin{tabular}{@{}lll@{}}\n');
fprintf(fid, '\\toprule\n');
fprintf(fid, '\\textbf{Parameter} & \\textbf{Symbol} & \\textbf{Value} \\\\ \\midrule\n');
fprintf(fid, 'Natural Frequency & $f_n$ & %.3f Hz \\\\\n', fn);
fprintf(fid, 'Natural Frequency & $\\omega_n$ & %.3f rad/s \\\\\n', wn);
fprintf(fid, 'Damping Ratio & $\\zeta$ & %.4f \\\\\n', zeta);
fprintf(fid, 'Settling Time & $T_s$ & %.3f s \\\\\n', Ts);
fprintf(fid, '\\bottomrule\n');
fprintf(fid, '\\end{tabular}\n');
fprintf(fid, '\\caption{Final computed vibration parameters}\n');
fprintf(fid, '\\end{table}\n');
fclose(fid);
figure(1);
plot(t, x, 'b-', 'LineWidth', 1.5); hold on;
plot(locs, peaks, 'ro', 'MarkerFaceColor','r');
xlabel('Time (s)','FontWeight','bold');
ylabel('Amplitude','FontWeight','bold');
title('Time-Domain Vibration Signal');
grid on;
legend('Signal','Peaks');
saveas(gcf, 'signal.png');
figure(2);
plot(1:length(peaks), log(peaks), 'ro-', 'LineWidth', 1.5);
xlabel('Cycle Number','FontWeight','bold');
ylabel('ln(Peak Amplitude)','FontWeight','bold');
title('Logarithmic Decrement Plot');
grid on;
saveas(gcf, 'logdecrement.png');
