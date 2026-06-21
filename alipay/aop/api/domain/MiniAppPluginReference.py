#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MiniAppPluginReference(AlipayModel):
    lazy: Optional[str] = None
    plugin_id: Optional[str] = None
    plugin_lazy: Optional[str] = None
    plugin_version: Optional[str] = None
