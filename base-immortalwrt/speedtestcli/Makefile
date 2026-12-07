# Replaces linkease's speedtestcli recipe, whose download URL (fw.koolcenter.com) returns 404.
# Official Ookla CLI binary. The build workflow downloads it and checks its SHA512 before make runs.
include $(TOPDIR)/rules.mk

PKG_NAME:=speedtestcli
PKG_VERSION:=1.2.0
PKG_RELEASE:=3
PKG_SOURCE:=ookla-speedtest-1.2.0-linux-aarch64.tgz
PKG_SOURCE_URL:=https://install.speedtest.net/app/cli/
PKG_HASH:=skip

include $(INCLUDE_DIR)/package.mk

define Package/speedtestcli
  SECTION:=net
  CATEGORY:=Network
  TITLE:=Ookla Speedtest CLI
  DEPENDS:=@aarch64
  URL:=https://www.speedtest.net/apps/cli
endef

define Build/Prepare
	mkdir -p $(PKG_BUILD_DIR)
	tar -xzf $(DL_DIR)/$(PKG_SOURCE) -C $(PKG_BUILD_DIR)
endef

define Build/Compile
endef

define Package/speedtestcli/install
	$(INSTALL_DIR) $(1)/usr/bin
	$(INSTALL_BIN) $(PKG_BUILD_DIR)/speedtest $(1)/usr/bin/speedtest
endef

$(eval $(call BuildPackage,speedtestcli))
