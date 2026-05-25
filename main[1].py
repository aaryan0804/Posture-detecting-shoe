from machine import ADC, Pin
import time

# =========================================================
# 🧍 USER WEIGHT CATEGORY INPUT
# =========================================================

print("\nSelect Weight Category:")
print("1 → 55–65 kg")
print("2 → 65–75 kg")
print("3 → 75–85 kg")

choice = input("Enter category number: ")

if choice == "1":
    GLOBAL_SCALE = 1.0
elif choice == "2":
    GLOBAL_SCALE = 0.85
elif choice == "3":
    GLOBAL_SCALE = 0.75
else:
    GLOBAL_SCALE = 1.0

print("Weight scale applied:", GLOBAL_SCALE)


# =========================================================
# 📍 PIN DEFINITIONS (AS PER YOUR INSOLE MAPPING)
# =========================================================

OUTER_LEFT_PIN  = 35
INNER_LEFT_PIN  = 33

OUTER_RIGHT_PIN = 34
INNER_RIGHT_PIN = 32

HEEL_PIN = 25
TOE_PIN  = 26

# =========================================================
# 🔧 ADC SETUP FUNCTION
# =========================================================

def setup_adc(pin):
    adc = ADC(Pin(pin))
    adc.atten(ADC.ATTN_11DB)
    adc.width(ADC.WIDTH_12BIT)
    return adc


inner_left  = setup_adc(INNER_LEFT_PIN)
outer_left  = setup_adc(OUTER_LEFT_PIN)
inner_right = setup_adc(INNER_RIGHT_PIN)
outer_right = setup_adc(OUTER_RIGHT_PIN)
heel        = setup_adc(HEEL_PIN)
toe         = setup_adc(TOE_PIN)


# =========================================================
# 🎚 INDIVIDUAL SENSOR SENSITIVITY
# =========================================================

SENS_IN_L  = 0.90
SENS_OUT_L = 0.90
SENS_IN_R  = 1.00
SENS_OUT_R = 0.95
SENS_HEEL  = 0.50
SENS_TOE   = 1.00


# =========================================================
# 📏 POSTURE THRESHOLDS
# =========================================================

DEAD_ZONE     = 500
PRONATION_TH  = 1150
HEEL_TOE_TH   = 850
FOOT_OFF_TH   = 800


# =========================================================
# 📊 SENSOR READ FUNCTION (WITH SCALING)
# =========================================================

def read_sensor(adc, sensitivity):
    total = 0
    for _ in range(5):
        total += adc.read()
        time.sleep_ms(5)

    avg = total // 5
    adjusted = avg * sensitivity * GLOBAL_SCALE
    return int(adjusted)


# =========================================================
# 🖥 DISPLAY HEADER
# =========================================================

print("\n👟 SMART SHOE POSTURE MONITOR")
print("IN_L | OUT_L | IN_R | OUT_R | HEEL | TOE | POSTURE")
print("-" * 75)


# =========================================================
# 🔁 MAIN LOOP
# =========================================================

while True:

    # -------- READ SENSORS --------
    val_in_l  = read_sensor(inner_left,  SENS_IN_L)
    val_out_l = read_sensor(outer_left,  SENS_OUT_L)
    val_in_r  = read_sensor(inner_right, SENS_IN_R)
    val_out_r = read_sensor(outer_right, SENS_OUT_R)
    val_heel  = read_sensor(heel,        SENS_HEEL)
    val_toe   = read_sensor(toe,         SENS_TOE)

    # -------- GROUP TOTALS --------
    inner_total = val_in_l + val_in_r
    outer_total = val_out_l + val_out_r
    total_force = inner_total + outer_total + val_heel + val_toe
    diff = inner_total - outer_total

    # =====================================================
    # 🧠 POSTURE CLASSIFICATION
    # =====================================================

    if total_force < FOOT_OFF_TH:
        posture = "FOOT OFF"
    elif diff < -PRONATION_TH:
        posture = "SUPINATION"
    elif diff > PRONATION_TH:
        posture = "OVER-PRONATION"
    elif val_toe > val_heel + HEEL_TOE_TH:
        posture = "LEANING FORWARD"
    elif val_heel > val_toe + HEEL_TOE_TH:
        posture = "LEANING BACK"
    elif abs(diff) < DEAD_ZONE:
        posture = "NORMAL"
    else:
        posture = "NORMAL"

    # =====================================================
    # 🖨 OUTPUT DISPLAY
    # =====================================================

    print(
        f"{val_in_l:4d} | "
        f"{val_out_l:4d} | "
        f"{val_in_r:4d} | "
        f"{val_out_r:4d} | "
        f"{val_heel:4d} | "
        f"{val_toe:4d} | {posture}"
    )

    time.sleep(0.5)
