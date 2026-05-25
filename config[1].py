# =========================================================
# ⚙️ config.py — Smart Shoe Posture Monitor Configuration
# =========================================================
# Edit this file to tune your sensor readings and thresholds
# without modifying main.py
# =========================================================

# -------- PIN DEFINITIONS --------
OUTER_LEFT_PIN  = 35
INNER_LEFT_PIN  = 33
OUTER_RIGHT_PIN = 34
INNER_RIGHT_PIN = 32
HEEL_PIN        = 25
TOE_PIN         = 26

# -------- SENSOR SENSITIVITY (per sensor) --------
# Range: 0.0 – 1.5 (1.0 = no adjustment)
SENS_IN_L  = 0.90
SENS_OUT_L = 0.90
SENS_IN_R  = 1.00
SENS_OUT_R = 0.95
SENS_HEEL  = 0.50
SENS_TOE   = 1.00

# -------- GLOBAL WEIGHT SCALE --------
# Set automatically based on user weight category at runtime
# 55–65 kg → 1.00
# 65–75 kg → 0.85
# 75–85 kg → 0.75
DEFAULT_SCALE = 1.0

# -------- POSTURE THRESHOLDS --------
DEAD_ZONE    = 500   # Minimum diff to trigger pronation/supination
PRONATION_TH = 1150  # Inner vs outer imbalance threshold
HEEL_TOE_TH  = 850   # Forward/backward lean threshold
FOOT_OFF_TH  = 800   # Total force below this = foot lifted

# -------- SAMPLING --------
SAMPLE_COUNT   = 5     # Number of ADC reads to average per sensor
SAMPLE_DELAY_MS = 5    # Delay (ms) between samples
LOOP_DELAY_S   = 0.5   # Delay (s) between display updates
