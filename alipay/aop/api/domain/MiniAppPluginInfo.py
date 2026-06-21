#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MiniAppPluginInfo(AlipayModel):
    package_url: Optional[str] = None
    plugin_id: Optional[str] = None
    require_version: Optional[str] = None
