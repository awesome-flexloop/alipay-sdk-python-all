#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MiniAppVersionBaseInfo(AlipayModel):
    app_version: Optional[str] = None
    build_source: Optional[str] = None
    bundle_id: Optional[str] = None
    create_time: Optional[str] = None
    description: Optional[str] = None
    ext_json: Optional[str] = None
    extend_info: Optional[str] = None
    gmt_modified: Optional[str] = None
    gray_start_time: Optional[str] = None
    inst_code: Optional[str] = None
    mini_app_id: Optional[str] = None
    new_package_url: Optional[str] = None
    new_plugin_url: Optional[str] = None
    offline_time: Optional[str] = None
    package_url: Optional[str] = None
    plugin_url: Optional[str] = None
    rollback_time: Optional[str] = None
    shelf_time: Optional[str] = None
    status: Optional[str] = None
    sub_status: Optional[str] = None
    template_extra: Optional[str] = None
    template_id: Optional[str] = None
    template_version: Optional[str] = None
