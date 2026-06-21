#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PluginUseConfigInfo(AlipayModel):
    bundle_id: Optional[str] = None
    gray_code: Optional[str] = None
    plugin_develop_version: Optional[str] = None
    status: Optional[str] = None
