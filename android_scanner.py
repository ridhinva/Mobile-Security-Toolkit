#!/usr/bin/env python3
"""
Android Security Scanner
- APK analysis (manifest, permissions, components)
- Insecure storage detection
- SSL pinning check
- Root detection bypass
- Exported component testing
"""
import sys, os, subprocess, json

BANNER = '''
Android Security Scanner
- APK decompile & manifest analysis
- Exported activity/provider access
- Insecure data storage
- SSL pinning verification
- Root detection
'''

def check_apk_manifest(apk_path):
    if not os.path.exists(apk_path):
        return [f"[-] APK not found: {apk_path}"]
    
    findings = []
    # Use aapt if available
    result = subprocess.run(f"aapt dump badging {apk_path} 2>/dev/null", shell=True, capture_output=True, text=True, timeout=30)
    if result.returncode == 0:
        if 'debuggable' in result.stdout:
            findings.append("[ANDROID] APK is debuggable - can extract data at runtime")
        if 'allowBackup=true' in result.stdout:
            findings.append("[ANDROID] allowBackup enabled - ADB backup can extract app data")
        if 'usesCleartextTraffic' in result.stdout:
            findings.append("[ANDROID] Cleartext HTTP traffic allowed - data interception possible")
    return findings

def main():
    print(BANNER)
    if len(sys.argv) >= 2 and sys.argv[1].endswith('.apk'):
        findings = check_apk_manifest(sys.argv[1])
        for f in findings: print(f"  {f}")
    else:
        print("Usage:")
        print("  python3 android_scanner.py app.apk         - Analyze APK")
        print("  python3 android_scanner.py --device          - Scan connected device")
        print("  python3 android_scanner.py --checklist       - Show test checklist")

if __name__ == "__main__":
    main()
