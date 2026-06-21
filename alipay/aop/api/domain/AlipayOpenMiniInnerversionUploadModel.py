#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MiniAppPluginReference import MiniAppPluginReference
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniInnerversionUploadModel(AlipayModel):
    app_origin: Optional[str] = None
    build_app_type: Optional[str] = None
    build_extra_info: Optional[str] = None
    build_extra_mini_project_config: Optional[str] = None
    build_js_permission: Optional[str] = None
    build_main_url: Optional[str] = None
    build_max_android_client_version: Optional[str] = None
    build_max_ios_client_version: Optional[str] = None
    build_min_android_client_version: Optional[str] = None
    build_min_ios_client_version: Optional[str] = None
    build_package_md_5: Optional[str] = None
    build_package_name: Optional[str] = None
    build_package_stream: Optional[str] = None
    build_qcloud_info: Optional[str] = None
    build_signed_pkg_url: Optional[str] = None
    build_source_pkg_size: Optional[str] = None
    build_source_pkg_url: Optional[str] = None
    build_sub_url: Optional[str] = None
    build_version: Optional[str] = None
    builded_package_size: Optional[str] = None
    builded_package_url: Optional[str] = None
    bundle_id: Optional[str] = None
    client_type: Optional[str] = None
    inst_code: Optional[str] = None
    mini_app_id: Optional[str] = None
    plugin_refs: Optional[List[MiniAppPluginReference]] = None
