#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MiniAppPluginReference import MiniAppPluginReference
from alipay.aop.api.domain.SubPackage import SubPackage
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniInnerversionPreviewUploadModel(AlipayModel):
    build_js_permission: Optional[str] = None
    build_pkg_url: Optional[str] = None
    build_plugin_url: Optional[str] = None
    builded_package_size: Optional[str] = None
    builded_plugin_size: Optional[str] = None
    bundle_id: Optional[str] = None
    extend_info: Optional[str] = None
    inst_code: Optional[str] = None
    main_url: Optional[str] = None
    mini_app_id: Optional[str] = None
    new_build_pkg_url: Optional[str] = None
    new_build_plugin_url: Optional[str] = None
    new_builded_package_size: Optional[str] = None
    new_builded_plugin_size: Optional[str] = None
    no_sign: Optional[str] = None
    plugin_refs: Optional[List[MiniAppPluginReference]] = None
    scene: Optional[str] = None
    sub_packages: Optional[List[SubPackage]] = None
