#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PluginUseConfigInfo import PluginUseConfigInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PluginUseRelationInfo(AlipayModel):
    beta_memo: Optional[str] = None
    beta_plugin_version: Optional[str] = None
    beta_qr_code_url: Optional[str] = None
    beta_status: Optional[str] = None
    gmt_active: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_invalid: Optional[str] = None
    mini_app_id: Optional[str] = None
    plugin_deploy_version: Optional[str] = None
    plugin_id: Optional[str] = None
    plugin_status: Optional[str] = None
    plugin_use_config_info_list: Optional[List[PluginUseConfigInfo]] = None
    plugin_version: Optional[str] = None
    run_mode_type: Optional[str] = None
    source_from: Optional[str] = None
