clc; clear; close all;

% Range of r
r = linspace(0, 3, 2000);

% Many damping ratio values
zeta_values = [0.0 0.05 0.1 0.2 0.3 0.4 0.5 0.6 0.7 0.8 0.9 1.0];

figure; hold on; grid on;

for zeta = zeta_values
    X_Y = (r.^2) ./ sqrt((1 - r.^2).^2 + (2*zeta*r).^2);
    plot(r, X_Y, 'LineWidth', 1.8, 'DisplayName', ['\zeta = ' num2str(zeta)]);
end

xlabel('r');
ylabel('X/Y');
title('Frequency Response for Many Damping Ratio Values');
legend('show', 'Location', 'northeastoutside'); % moves legend outside
set(gca, 'FontSize', 12);
