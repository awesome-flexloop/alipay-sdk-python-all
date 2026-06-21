#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniPluginuseconfigUpgradeModel(AlipayModel):
    bundle_id: Optional[str] = None
    plugin_dev_version: Optional[str] = None
    plugin_id: Optional[str] = None
    strategy_value: Optional[str] = None
