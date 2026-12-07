"""Run inside the base tree: make the S20P image Wi-Fi-less.

The base builds its Wi-Fi-less sibling (clx_s20m) by removing a list of packages;
copy exactly that list into the clx_s20p definition.
"""
import re
import sys

PATH = "target/linux/mediatek/image/filogic-ext.mk"
text = open(PATH, encoding="utf-8").read()


def block(name):
    m = re.search(r"^define Device/" + name + r"$.*?^endef$", text, re.M | re.S)
    if not m:
        sys.exit("s20p-no-wifi: device %s not found" % name)
    return m.group(0)


s20m, s20p = block("clx_s20m"), block("clx_s20p")
start = s20m.find("  DEVICE_PACKAGES +=")
if start < 0 or "-kmod-mt_wifi" not in s20m or "DEVICE_PACKAGES" in s20p:
    sys.exit("s20p-no-wifi: the base definitions changed, check by hand")
removal = s20m[start:s20m.rindex("endef")]
# default-settings-chn points the apk feeds at a third-party mirror
new = s20p[:s20p.rindex("endef")] + removal + "  DEVICE_PACKAGES += -default-settings-chn" + chr(10) + "endef"
open(PATH, "w", encoding="utf-8").write(text.replace(s20p, new))
print(new)
