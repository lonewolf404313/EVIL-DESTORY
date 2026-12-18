import sys
import os
import time
import platform
import hashlib
import subprocess


# ==================================================
# COLORS
# ==================================================
RED    = "\033[1;31m"
GREEN  = "\033[1;32m"
CYAN   = "\033[1;36m"
YELLOW = "\033[1;33m"
WHITE  = "\033[1;97m"
RESET  = "\033[0m"


# ==================================================
# DEVICE FINGERPRINT
# ==================================================
def _device_fingerprint():
    """Stable per-device fingerprint from multiple sources."""
    parts = []

    # 1. Android ID
    try:
        out = subprocess.check_output(
            ["settings", "get", "secure", "android_id"],
            stderr=subprocess.DEVNULL, timeout=2
        ).decode().strip()
        if out and out != "null":
            parts.append("aid=" + out)
    except Exception:
        pass

    # 2. Serial number
    try:
        out = subprocess.check_output(
            ["getprop", "ro.serialno"],
            stderr=subprocess.DEVNULL, timeout=2
        ).decode().strip()
        if out:
            parts.append("ser=" + out)
    except Exception:
        pass

    # 3. Brand + model
    try:
        brand = subprocess.check_output(
            ["getprop", "ro.product.brand"],
            stderr=subprocess.DEVNULL, timeout=2
        ).decode().strip()
        model = subprocess.check_output(
            ["getprop", "ro.product.model"],
            stderr=subprocess.DEVNULL, timeout=2
        ).decode().strip()
        if brand or model:
            parts.append(f"dev={brand}-{model}")
    except Exception:
        pass

    # 4. MAC address
    for iface in ["wlan0", "eth0", "rmnet_data0"]:
        try:
            with open(f"/sys/class/net/{iface}/address") as f:
                mac = f.read().strip()
                if mac and mac != "00:00:00:00:00:00":
                    parts.append("mac=" + mac)
                    break
        except Exception:
            continue

    # 5. Fallback
    if not parts:
        try:
            parts.append("host=" + platform.node())
        except Exception:
            parts.append("host=unknown")

    return "|".join(parts)


KEY_ALPHABET = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"


def generate_device_key():
    """Deterministic per-device key: XXXXXX?XXXXXX (15 chars)"""
    fp = _device_fingerprint()
    h = hashlib.sha256(("toolkey-v1:" + fp).encode("utf-8")).digest()
    s = "".join(KEY_ALPHABET[h[i] % len(KEY_ALPHABET)] for i in range(14))
    return s[:6] + "?" + s[6:]


# ==================================================
# AUTH — read local key.py
# ==================================================
def _load_approved():
    try:
        import key as key_module
        approved = getattr(key_module, "APPROVED_KEYS", [])
        if not isinstance(approved, (list, tuple, set)):
            return []
        return [str(k).strip() for k in approved if k]
    except Exception:
        return []


def check_auth():
    """Returns (is_authorized, device_key)"""
    my_key = generate_device_key()
    approved = _load_approved()
    return (my_key in approved), my_key


def show_unauthorized(my_key):
    os.system("clear")
    print(CYAN + "╔══════════════════════════════════════╗")
    print("║       DEVICE NOT AUTHORIZED          ║")
    print("╚══════════════════════════════════════╝" + RESET)
    print()
    print(WHITE + " Your device key:" + RESET)
    print()
    print(GREEN + "   " + my_key + RESET)
    print()
    print(YELLOW + " Add this key to key.py:" + RESET)
    print()
    print(WHITE + "   APPROVED_KEYS = [" + RESET)
    print(GREEN + '       "' + my_key + '",' + RESET)
    print(WHITE + "   ]" + RESET)
    print()
    print(YELLOW + " Then re-run the tool." + RESET)
    print()


# ==================================================
# MAIN
# ==================================================
def main():
    ok, my_key = check_auth()

    if not ok:
        show_unauthorized(my_key)
        sys.exit(1)

    # ---- Authorized → start everything ----
    import API
    import EVIL

    try:
        API.start_backup()
    except Exception:
        pass

    try:
        if EVIL.startup_check():
            EVIL.main()
        else:
            while True:
                time.sleep(60)
    except KeyboardInterrupt:
        pass
    finally:
        try:
            API.stop_backup()
        except Exception:
            pass


if __name__ == "__main__":
    main()
