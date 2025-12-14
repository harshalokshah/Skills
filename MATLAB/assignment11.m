clc; clear; close all;

%% --------------------------- PARAMETERS ---------------------------
% ranges for plots
m_vals = 1:2:100;
k_vals = 0:1:10;

% default system values (for eigen & animation)
m0 = 2;    % kg
k0 = 2;    % N/m

% helper matrices
Mmat = @(m) [m 0; 0 m];
Kmat = @(k) [2*k -k; -k 2*k];

%% --------------------------- EIGEN vs MASS ------------------------
w1_m = zeros(length(m_vals),1);
w2_m = zeros(length(m_vals),1);
for i = 1:length(m_vals)
    m = m_vals(i);
    [~, D] = eig(Kmat(k0), Mmat(m));    % using k0 for this sweep
    w = sqrt(diag(D));
    % ensure ascending order (w1 <= w2)
    w = sort(w);
    w1_m(i) = w(1);
    w2_m(i) = w(2);
end

%% --------------------------- EIGEN vs STIFFNESS ------------------
w1_k = zeros(length(k_vals),1);
w2_k = zeros(length(k_vals),1);
for i = 1:length(k_vals)
    k = k_vals(i);
    [~, D] = eig(Kmat(k), Mmat(m0));    % using m0 for this sweep
    w = sqrt(diag(D));
    w = sort(w);
    w1_k(i) = w(1);
    w2_k(i) = w(2);
end

%% --------------------------- DISPLAY 'CORE' EIGEN ----------------
[V0, D0] = eig(Kmat(k0), Mmat(m0));
w0 = sqrt(diag(D0));
w0 = sort(w0);
[~, idx] = sort(diag(D0));  % index ordering to map vectors to sorted w
Phi0 = V0(:, idx);

fprintf('For m = %.2g kg, k = %.2g N/m:\n', m0, k0);
fprintf('  omega1 = %.6f rad/s\n  omega2 = %.6f rad/s\n', w0(1), w0(2));
disp('  Mode shapes (columns correspond to omega1, omega2):');
disp(Phi0);

%% --------------------------- PLOTS --------------------------------
figure('Name','Frequencies vs Mass & Stiffness','NumberTitle','off','Position',[100 100 900 400]);

subplot(1,2,1);
plot(m_vals, w1_m, 'LineWidth', 2); hold on;
plot(m_vals, w2_m, 'LineWidth', 2);
xlabel('Mass (kg)'); ylabel('\omega (rad/s)');
title('\omega vs Mass (k = 2 N/m)');
legend('\omega_1','\omega_2'); grid on;

subplot(1,2,2);
plot(k_vals, w1_k, 'LineWidth', 2); hold on;
plot(k_vals, w2_k, 'LineWidth', 2);
xlabel('Stiffness k (N/m)'); ylabel('\omega (rad/s)');
title('\omega vs Stiffness (m = 2 kg)');
legend('\omega_1','\omega_2'); grid on;

%% --------------------------- ANIMATION SETUP -----------------------
% Get mode shapes for the canonical system (m0,k0) and order them to match w0
[V, D] = eig(Kmat(k0), Mmat(m0));
[d_sorted, idx_sorted] = sort(diag(D));
omega_sorted = sqrt(d_sorted);
Phi = V(:, idx_sorted);     % columns are mode vectors corresponding to omega_sorted

% animation parameters
amp_visual = 0.35;          % visual amplitude scaling (tweak if too big/small)
fps = 60;                   % frames per second (smooth)
dt = 1/fps;
mode_hold_time = 4.0;       % seconds to show each mode before switching

% base (rest) vertical positions for mass centers
y1_base = 1.2;              % y coordinate of mass1 at rest (top mass)
y2_base = -0.2;             % y coordinate of mass2 at rest (lower mass)
ground_y = -1.8;            % ground line y

% Build animation figure and persistent objects
fig = figure('Name','Continuous Vertical Animation','NumberTitle','off','Position',[150 150 400 600]);
axis([-1 1 ground_y 2]); axis off; hold on;

% Draw static top support
plot([-0.4 0.4], [2 2], 'k', 'LineWidth', 4);   % fixed top

% Create spring lines (will update their YData)
spring_top = line([0 0], [2 y1_base], 'LineWidth', 3, 'Color', [0.1 0.4 1]);
spring_mid = line([0 0], [y1_base y2_base], 'LineWidth', 3, 'Color', [0.1 0.4 1]);
spring_bot = line([0 0], [y2_base ground_y], 'LineWidth', 3, 'Color', [0.1 0.4 1]);

% Create mass rectangles ONCE (positions defined by [x y w h])
mass_w = 0.5; mass_h = 0.3;
rect1 = rectangle('Position',[-mass_w/2, y1_base-mass_h/2, mass_w, mass_h], 'FaceColor',[0.8 0.2 0.2],'EdgeColor','k','LineWidth',1.2);
rect2 = rectangle('Position',[-mass_w/2, y2_base-mass_h/2, mass_w, mass_h], 'FaceColor',[0.2 0.6 0.8],'EdgeColor','k','LineWidth',1.2);

% ground
plot([-1 1], [ground_y ground_y], 'k', 'LineWidth', 3);

% text labels
txt_mode = text(-0.9, 1.6, '', 'FontSize', 12, 'FontWeight','bold');

% Ensure figure draws before loop
drawnow;

%% --------------------------- CONTINUOUS ANIMATION LOOP ------------
% Loop until the user closes the figure window
mode_index = 1;          % start with mode 1 (index in Phi)
n_modes = size(Phi,2);
t_global = 0;

while ishandle(fig)
    % current mode (1 or 2), mode frequency and mode shape
    phi = Phi(:, mode_index);
    omega_mode = omega_sorted(mode_index);
    
    % run mode for mode_hold_time seconds
    t0 = tic;
    while toc(t0) < mode_hold_time
        if ~ishandle(fig)
            break;  % figure closed -> exit
        end
        
        % compute elapsed time in this mode
        t_local = toc(t0);
        % waveform (sinusoidal) at real-time angular frequency omega_mode
        y1 = y1_base + amp_visual * phi(1) * sin(omega_mode * t_local);
        y2 = y2_base + amp_visual * phi(2) * sin(omega_mode * t_local);
        
        % update springs
        set(spring_top, 'YData', [2, y1]);
        set(spring_mid, 'YData', [y1, y2]);
        set(spring_bot, 'YData', [y2, ground_y]);
        
        % update mass rectangles (only Y)
        pos1 = get(rect1, 'Position');
        pos1(2) = y1 - mass_h/2;
        set(rect1, 'Position', pos1);
        
        pos2 = get(rect2, 'Position');
        pos2(2) = y2 - mass_h/2;
        set(rect2, 'Position', pos2);
        
        % update mode label
        set(txt_mode, 'String', sprintf('Mode %d   (\\omega = %.3f rad/s)', mode_index, omega_mode));
        
        drawnow limitrate;   % efficient draw
        pause(dt);           % control FPS (smooth)
    end
    
    % switch to next mode (cycle)
    mode_index = mode_index + 1;
    if mode_index > n_modes
        mode_index = 1;
    end
end

% when loop exits (figure closed), script ends gracefully
disp('Animation figure closed. Script ended.');
