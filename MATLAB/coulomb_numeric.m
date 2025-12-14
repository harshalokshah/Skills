clear; clc;

ENTRY = '2023MEB1344';   % <-- given

digitsOnly = regexp(ENTRY,'\d','match');
digitsStr  = [digitsOnly{:}];   % e.g. '20231344'

if numel(digitsStr) < 4
    error('Entry number does not contain 4 digits.');
end
last4 = str2double(digitsStr(end-3:end));

last2 = str2double(digitsStr(end-1:end));
if last2 == 0
    last2 = 12; % arbitrary 2-digit fallback (10-20), per problem stmt
end

idx = find(digitsStr ~= '0', 1, 'last');
if isempty(idx)
    idx = numel(digitsStr); 
end
last_nonzero_digit = str2double(digitsStr(idx));

% Parameters per instructions
k   = last4 + 301;             % N/m
m   = last_nonzero_digit;      % kg (fallback rule applied)
x0  = last_nonzero_digit * 0.001; % m
v0  = last2;                   % m/s
mu  = last_nonzero_digit * 0.01;

g   = 9.81; 
Fc  = mu * m * g;              % Coulomb friction magnitude (N)
wn  = sqrt(k/m);

fprintf('Using ENTRY=%s\nk = %g N/m, m = %g kg, x0 = %.6f m, v0 = %.3f m/s, mu = %.3f, Fc = %.6f N, wn = %.4f rad/s\n', ...
    ENTRY, k, m, x0, v0, mu, Fc, wn);

tMax        = 5;        % total simulation time (s) — increase if required
maxSegments = 200;      % max number of half-cycles to allow
eps_nudge   = 1e-6;     % tiny velocity to avoid repeated zero-detection

T_all = []; X_all = [];

t_global = 0;
x_curr = x0;
v_curr = v0;

if abs(v_curr) < 1e-12
    if k*abs(x_curr) <= Fc
        warning('System sticks at t=0 (|k*x0| <= Fc). No motion.');
        figure; plot(0, x_curr, 'o'); xlabel('t'); ylabel('x'); title('Stuck at t=0'); return;
    else
        v_curr = -sign(k*x_curr)*eps_nudge;
    end
end

s = sign(v_curr);  % sign of friction during the current segment

seg = 0;
while (t_global < tMax) && (seg < maxSegments)
    seg = seg + 1;
    tspan = [0, tMax - t_global]; % integrate until either event or remaining time
    
    odefun = @(t,y) [ y(2); (-k*y(1) - s*Fc)/m ];
    
    options = odeset('Events', @eventVelZero, 'RelTol',1e-8, 'AbsTol',1e-9);
    [tt, yy, te, ye, ie] = ode45(odefun, tspan, [x_curr; v_curr], options);
    
    T_all = [T_all; (t_global + tt(:))];
    X_all = [X_all; yy(:,1)];
    
    t_global = t_global + tt(end);
    
    if isempty(te)
        % No velocity-zero event found within the remaining simulation time -> done
        break;
    end
    
    x_event = ye(1);
    v_event = ye(2);  % should be approx 0
    
    if k * abs(x_event) <= Fc + 1e-12
        % System sticks — append a short flat segment to show arrest and exit
        T_all = [T_all; t_global + (0:0.01:0.05)']; %#ok<*AGROW>
        X_all = [X_all; repmat(x_event, numel(0:0.01:0.05),1)];
        break;
    end
    
    % Otherwise change friction sign for next half-cycle and "nudge" velocity a tiny amount
    s = -s;
    x_curr = x_event;
    v_curr = s * eps_nudge;   % small nudge to let the solver move away from v=0
end

figure('Color','w');
plot(T_all, X_all, 'LineWidth', 1.5);
grid on; box on;
xlabel('Time (s)');
ylabel('Displacement x(t) (m)');
title('SDOF free vibration with Coulomb damping (numeric)');
hold on;
yline(+Fc/k, '--', 'F_c/k'); yline(-Fc/k, '--', '-F_c/k');
txt = sprintf('k=%g N/m, m=%g kg, mu=%.3f, F_c=%.4f N, \\omega_n=%.3f rad/s', k, m, mu, Fc, wn);
annotation('textbox',[0.15 0.78 0.7 0.12],'String',txt,'EdgeColor','none');

function [value, isterminal, direction] = eventVelZero(~, y)
    value = y(2);        % we want v = 0
    isterminal = 1;      % stop the integrator at event
    direction = 0;       % detect all zero crossings
end
