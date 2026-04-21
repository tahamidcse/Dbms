% CSE 3222: Digital Signal Processing Lab
% Question 2: Create a noisy signal (10 Hz + 100 Hz noise)
% Design a low-pass FIR filter (cutoff = 20 Hz, Hamming window)
% Filter using convolution

%% 1. Parameters
fs = 500;               % Sampling frequency (Hz) - must be > 2*100Hz
t = 0:1/fs:1;           % Time vector (1 second)

%% 2. Create noisy signal (10 Hz sine + 100 Hz noise)
signal = sin(2*pi*10*t);        % Desired 10 Hz signal
noise = 0.5 * sin(2*pi*100*t);  % 100 Hz noise
noisy_signal = signal + noise;   % Noisy signal

%% 3. Plot noisy signal
figure;
subplot(3,1,1);
plot(t, noisy_signal);
title('Noisy Signal (10 Hz + 100 Hz noise)');
xlabel('Time (s)');
ylabel('Amplitude');
grid on;

%% 4. Design low-pass FIR filter (Hamming window, cutoff = 20 Hz)
fc = 20;                % Cutoff frequency (Hz)
fc_norm = fc / (fs/2);  % Normalized cutoff (0 to 1)
N = 31;                 % Filter order (odd number for symmetry)

% Hamming window method
h = fir1(N-1, fc_norm, 'low', hamming(N));

%% 5. Apply filter using convolution
filtered_signal = conv(noisy_signal, h, 'same');

%% 6. Plot filtered signal
subplot(3,1,2);
plot(t, filtered_signal);
title('Filtered Signal (After FIR Filter, fc = 20 Hz)');
xlabel('Time (s)');
ylabel('Amplitude');
grid on;

%% 7. Plot filter coefficients
subplot(3,1,3);
stem(0:N-1, h);
title('FIR Filter Coefficients (Hamming Window)');
xlabel('Sample Index');
ylabel('Amplitude');
grid on;

%% 8. Frequency domain analysis (optional - for verification)
figure;
freqz(h, 1, 1024, fs);
title('Frequency Response of FIR Filter');

% Plot spectrum of noisy vs filtered signal
figure;
NFFT = 1024;
S_noisy = fft(noisy_signal, NFFT);
S_filtered = fft(filtered_signal, NFFT);
f = fs * (0:(NFFT/2)) / NFFT;

subplot(2,1,1);
plot(f, abs(S_noisy(1:NFFT/2+1)));
title('Spectrum of Noisy Signal');
xlabel('Frequency (Hz)');
ylabel('Magnitude');
xlim([0 150]);
grid on;

subplot(2,1,2);
plot(f, abs(S_filtered(1:NFFT/2+1)));
title('Spectrum of Filtered Signal');
xlabel('Frequency (Hz)');
ylabel('Magnitude');
xlim([0 150]);
grid on;

%% Display results
disp('Filter Design Complete');
disp(['Sampling frequency: ' num2str(fs) ' Hz']);
disp(['Cutoff frequency: ' num2str(fc) ' Hz']);
disp(['Filter length: ' num2str(N)]);
