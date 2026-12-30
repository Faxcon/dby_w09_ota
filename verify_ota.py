#!/usr/bin/env python3
"""Check that a ROM package was signed with the release key of this project.

usage: python3 verify_ota.py <package.zip>      needs openssl
"""
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile

FINGERPRINT = "9879a83ebaa492229b0d3e39684cc0b9fe0a51d0fe0f22d2c15da04c6c63d68b"


def main(path):
    size = os.path.getsize(path)
    with open(path, "rb") as f, tempfile.TemporaryDirectory() as tmp:
        # Android signs the whole file. The signature is in the zip comment, the last 6 bytes tell where.
        f.seek(-6, os.SEEK_END)
        footer = f.read(6)
        start = int.from_bytes(footer[0:2], "little")
        comment = int.from_bytes(footer[4:6], "little")
        if footer[2:4] != b"\xff\xff" or not 6 < start <= comment:
            return "the package is not signed"
        f.seek(size - start)
        with open(tmp + "/signature", "wb") as o:
            o.write(f.read(start - 6))

        text = subprocess.run(["openssl", "pkcs7", "-inform", "DER", "-in", tmp + "/signature", "-print_certs"],
                              capture_output=True, text=True).stdout
        for pem in re.findall(r"-----BEGIN CERTIFICATE-----.*?-----END CERTIFICATE-----", text, re.S):
            der = subprocess.run(["openssl", "x509", "-outform", "DER"], input=pem.encode(), capture_output=True).stdout
            if hashlib.sha256(der).hexdigest() == FINGERPRINT:
                break
        else:
            return "the package is signed with another key"
        with open(tmp + "/cert.pem", "w") as o:
            o.write(pem + "\n")

        with open(tmp + "/data", "wb") as o:
            f.seek(0)
            shutil.copyfileobj(f, o, 1 << 22)
            o.truncate(size - comment - 2)
        result = subprocess.run(["openssl", "cms", "-verify", "-binary", "-inform", "DER", "-in", tmp + "/signature",
                                 "-content", tmp + "/data", "-certfile", tmp + "/cert.pem", "-nointern", "-noverify",
                                 "-out", os.devnull], capture_output=True)
        if result.returncode:
            return "the package was changed after it was signed"
    return None


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    problem = main(sys.argv[1])
    print("BAD: %s. Do not install it." % problem if problem else "OK: signed with the release key of this project.")
    sys.exit(bool(problem))
