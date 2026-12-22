# ============================================================
# 🔥 DEMON ASCII HEADER (Your Fantasy Curved Style) 🔥
# ============================================================

RED = "\033[91m"
MAGENTA = "\033[95m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
RESET = "\033[0m"

print(f"""
{RED}           ¸.·°²~--.,¸              ¸.-·~~~~~-·-.¸              ¸.-~°²·-.{RESET}
{MAGENTA}        ,·'        `;;;;;·.¸     ¸·'              '·¸       ¸·'        `·.{RESET}
{MAGENTA}       ;            ¸;;;¸:::   ,:                    ':¸   ;             ;{RESET}
{CYAN}       ;             *;:'::.  ,:'                      ':, ;             ;{RESET}
{CYAN}       ';            ,::::...;:        ¸.-~^°”'¹^~-.     ':;            :'{RESET}
{YELLOW}        ',         .;--·~·-.;:..   ¸.-'                '·.  ',         .´{RESET}
{YELLOW}          '·.     ,;           `·:;¸¸¸¸,.-·¹´            ';';'       ¸·'{RESET}
{RED}             `·¸  ';   ,--~·-,¸        ¸,.·~~---,·-      ¸';;';   ¸·´{RESET}
{RED}                ';  ';   o   '·,-·~·'¸',   o      ;'      ,'°”´'¹^~·-.{RESET}
{MAGENTA}                 '·.  ¸   '·¸___¸,·,¹´;     __¸,.·´        ':{RESET}
{MAGENTA}               ¸.-·~¬ '·¸   ¨¯¨¨¨¨¨¯   ¸·*¯¯¨”'°²-·-.¸{RESET}
{CYAN}            ,:'     ¸,.·------'°º~~·¹'´      --,----·-.¸  '·,{RESET}
{CYAN}           ,'      ;'           ';:               :';       '·,  ':{RESET}
{YELLOW}         ¸.'-·~·¸               ';:               :';     ¸.-·~'·¸{RESET}
{YELLOW}        ;' , , , \\              ;:.  ~·--        :':     '/ , , , ';{RESET}
{RED}         ¯¨¨¨''²-·'            ,';    ¨¨¯¯¨         :':.  '·-²'¨¨¨¯{RESET}
{MAGENTA}                           ,:':                       ::,{RESET}
{MAGENTA}                          ;:        _                 .:;{RESET}
{CYAN}                          '·;      :;;'¯¨`”°¹^~·¸-    :;'{RESET}
{CYAN}                             ':;   :;'             ',   ,'{RESET}
{RED}               ¸.-¸.·¸.---,.--·' ¨¨¨;             ;¨¨`'·--··~~~-.~-.-.{RESET}
{RED}              ; ;  :'      ¸‚.-·^¹ˆ¨               ¨`”°^~-.¸     ¸.'  :'¸'{RESET}
{RED}               `^~'·~^´                                   ¨¨¨ ¨¨¨¨¨{RESET}
""")

# ============================================================
# 🔥 IMPORTS & CONSTANTS
# ============================================================

import subprocess
import re
import time
from datetime import datetime

GREEN = "\033[92m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
MAGENTA = "\033[95m"
RED = "\033[91m"
RESET = "\033[0m"

APP_NAMES = {
    "com.android.chrome": "🌐 Google Chrome",
    "com.whatsapp": "💬 WhatsApp",
    "com.instagram.android": "📸 Instagram",
    "com.google.android.youtube": "▶️ YouTube",
    "com.android.settings": "⚙️ Phone Settings",
    "com.sec.android.app.launcher": "🏠 Home Screen (Samsung)",
    "com.miui.home": "🏠 Home Screen (Xiaomi)",
    "com.facebook.katana": "📘 Facebook",
    "com.snapchat.android": "👻 Snapchat",
    "com.twitter.android": "🐦 Twitter"
}

LOG_FILE = "activity_log.txt"

# ============================================================
# 🔥 LOGGING FUNCTION
# ============================================================

def save_to_file(text):
    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(text + "\n")

# ============================================================
# 🔥 DEVICE LISTING & SELECTION
# ============================================================

def list_connected_devices():
    result = subprocess.run(["adb", "devices"], capture_output=True, text=True)
    lines = result.stdout.strip().split("\n")[1:]

    devices = []
    for line in lines:
        if "\tdevice" in line:
            device_id = line.split("\t")[0]
            devices.append(device_id)

    return devices


def choose_device():
    devices = list_connected_devices()

    if not devices:
        print(f"{RED}[!] No devices detected!{RESET}")
        return None

    print(f"{CYAN}========================================={RESET}")
    print(f"{CYAN}   📱 Connected Android Devices List      {RESET}")
    print(f"{CYAN}========================================={RESET}")

    for i, dev in enumerate(devices, 1):
        conn_type = "Wi‑Fi (wlan0)" if ":" in dev else "USB (eth0)"
        print(f"{YELLOW}{i}. {dev}  [{conn_type}]{RESET}")

    print()
    choice = input(f"{MAGENTA}Select device number to monitor: {RESET}")

    try:
        choice = int(choice)
        if 1 <= choice <= len(devices):
            selected = devices[choice - 1]
            print(f"{GREEN}[*] Selected Device: {selected}{RESET}")
            return selected
        else:
            print(f"{RED}[!] Invalid selection!{RESET}")
            return None
    except ValueError:
        print(f"{RED}[!] Invalid input! Enter a number.{RESET}")
        return None

# ============================================================
# 🔥 BATTERY INFO
# ============================================================

def get_battery_info(adb_target):
    result = subprocess.run(
        adb_target + ["shell", "dumpsys", "battery"],
        capture_output=True, text=True, errors="ignore"
    )
    output = result.stdout
    level_match = re.search(r"level:\s*(\d+)", output)
    usb_match = re.search(r"USB powered:\s*(\w+)", output)
    ac_match = re.search(r"AC powered:\s*(\w+)", output)
    
    level = level_match.group(1) if level_match else "Unknown"
    is_charging = (usb_match and usb_match.group(1) == "true") or (ac_match and ac_match.group(1) == "true")
    status = "Charging ⚡" if is_charging else "Discharging 🔋"
    return f"Battery: {level}% ({status})"

# ============================================================
# 🔥 SUMMARY PRINT
# ============================================================

def format_duration(seconds):
    mins, secs = divmod(int(seconds), 60)
    if mins > 0:
        return f"{mins}m {secs}s"
    return f"{secs}s"


def print_summary(usage_data):
    print(f"{CYAN}========================================={RESET}")
    print(f"{CYAN}   🔥 ANDROID ACTIVITY LAB MONITOR 🔥    {RESET}")
    print(f"{CYAN}========================================={RESET}")
    print(f"{MAGENTA}      📱 Device Activity Tracker        {RESET}")
    print(f"{GREEN}      ⚡ Real‑Time Logcat Monitoring     {RESET}")
    print(f"{YELLOW}      App Usage & Screen‑Time Stats     {RESET}")
    print()

    save_to_file("\n--- SESSION SCREEN TIME REPORT ---")
    
    if not usage_data:
        print("No app usage recorded.")
        return

    sorted_apps = sorted(usage_data.items(), key=lambda x: x[1], reverse=True)
    for app, total_sec in sorted_apps:
        formatted_time = format_duration(total_sec)
        report_line = f"{app:<25} : {formatted_time}"
        print(f"{GREEN}{report_line}{RESET}")
        save_to_file(report_line)
    print(f"{CYAN}========================================={RESET}\n")

# ============================================================
# 🔥 MAIN MONITOR FUNCTION
# ============================================================

def start_monitor():
    print(f"{CYAN}========================================={RESET}")
    print(f"{CYAN}   LOCAL ANDROID ACTIVITY LAB MONITOR    {RESET}")
    print(f"{CYAN}========================================={RESET}")

    selected_device = choose_device()
    if not selected_device:
        return

    adb_target = ["adb", "-s", selected_device]

    battery_status = get_battery_info(adb_target)
    print(f"{GREEN}[*] Device Connected | {battery_status}{RESET}\n")
    save_to_file(f"\n--- Session Started | {battery_status} ---")

    app_usage = {}
    current_app = None
    app_start_time = None

    try:
        while True:

            subprocess.run(adb_target + ["logcat", "-c"])

            process = subprocess.Popen(
                adb_target + ["logcat", "-v", "brief", "ActivityTaskManager:I", "PowerManagerService:I", "*:S"],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                errors="ignore"
            )

            print(f"{GREEN}[*] Live monitoring active... (Ctrl+C to exit){RESET}\n")

            for line in process.stdout:
                now = datetime.now()
                timestamp = now.strftime("%Y-%m-%d %H:%M:%S")

                if "Displayed " in line:
                    match = re.search(r"Displayed ([a-zA-Z0-9._]+)/", line)
                    if match:
                        package_name = match.group(1)
                        readable_name = APP_NAMES.get(package_name, package_name)

                        if current_app and app_start_time:
                            elapsed = (now - app_start_time).total_seconds()
                            app_usage[current_app] = app_usage.get(current_app, 0) + elapsed

                        current_app = readable_name
                        app_start_time = now

                        print(f"[{timestamp}] {YELLOW}>>> {readable_name} OPENED{RESET}")
                        save_to_file(f"[{timestamp}] >>> {readable_name} ({package_name}) OPENED")

                elif "Going to sleep due to" in line:
                    if current_app and app_start_time:
                        elapsed = (now - app_start_time).total_seconds()
                        app_usage[current_app] = app_usage.get(current_app, 0) + elapsed
                        current_app = None
                        app_start_time = None

                    curr_batt = get_battery_info(adb_target)
                    print(f"[{timestamp}] {MAGENTA}* SCREEN OFF ({curr_batt}) *{RESET}")
                    save_to_file(f"[{timestamp}] * SCREEN OFF ({curr_batt}) *")

            process.wait()
            time.sleep(2)

    except KeyboardInterrupt:
        if current_app and app_start_time:
            elapsed = (datetime.now() - app_start_time).total_seconds()
            app_usage[current_app] = app_usage.get(current_app, 0) + elapsed

        if 'process' in locals():
            process.terminate()
        
        print_summary(app_usage)

# ============================================================
# 🔥 RUN
# ============================================================

if __name__ == "__main__":
    start_monitor()
