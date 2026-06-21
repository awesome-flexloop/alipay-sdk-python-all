#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PluginBetaItemInfo(AlipayModel):
    app_name: Optional[str] = None
    beta_status: Optional[str] = None
    memo: Optional[str] = None
    mini_app_id: Optional[str] = None
    plugin_id: Optional[str] = None
    plugin_version: Optional[str] = None
    qr_code_url: Optional[str] = None
