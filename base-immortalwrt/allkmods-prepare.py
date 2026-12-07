#!/usr/bin/env python3
"""Run inside the base tree, only for the all-kmods variant.

1. Fix a known file-name mismatch in the base (vendor patch renames the Aeonsemi PHY module).
2. When an optional module file was not produced, record it in missing-modules.txt and go on,
   instead of stopping at the first one. The workflow removes those packages afterwards and
   lists them in the release.
"""
import sys


def replace(path, old, new, count):
    with open(path, encoding="utf-8", newline="") as f:
        text = f.read()
    found = text.count(old)
    if found != count:
        sys.exit(f"allkmods-prepare: {path}: expected {count} of {old!r}, found {found}")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text.replace(old, new))
    print(f"allkmods-prepare: patched {path}: {old!r}")


MK = "package/kernel/linux/modules/netdevices.mk"
replace(MK, "$(LINUX_DIR)/drivers/net/phy/as21xxx.ko", "$(LINUX_DIR)/drivers/net/phy/aeon_as21xxx.ko", 1)
replace(MK, "$(call AutoLoad,18,as21xxx)", "$(call AutoLoad,18,aeon_as21xxx)", 1)

# Makefile recipe lines end in "space backslash"; the lines are tab-indented.
CONT = " " + chr(92) + chr(10)
TABS = chr(9) * 4
SAY = "echo \"ERROR: module '$$$$$$$$mod' is missing.\" >&2;"
RECORD = 'echo "kmod-$(1) $$$$$$$$mod" >> $(TOPDIR)/missing-modules.txt;'
replace(
    "include/kernel.mk",
    SAY + CONT + TABS + "exit 1;" + CONT,
    SAY + CONT + TABS + RECORD + CONT,
    1,
)
