# Empty package required by the iStore entry app-meta-aria2 (same definition as linkease/openwrt-app-meta dummy/).
include $(TOPDIR)/rules.mk

PKG_NAME:=aria2-entry-deps
PKG_VERSION:=0.00
PKG_RELEASE:=1

include $(INCLUDE_DIR)/package.mk

define Package/aria2-entry-deps
  SECTION:=utils
  CATEGORY:=Utilities
  TITLE:=Dependencies of the aria2 app entry
  DEPENDS:=+coreutils-base64
  PKGARCH:=all
endef

define Build/Compile
endef

define Package/aria2-entry-deps/install
	$(INSTALL_DIR) $(1)
endef

$(eval $(call BuildPackage,aria2-entry-deps))
