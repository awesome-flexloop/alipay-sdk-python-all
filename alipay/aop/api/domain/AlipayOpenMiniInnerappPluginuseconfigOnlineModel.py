#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniInnerappPluginuseconfigOnlineModel(AlipayModel):
    app_origin: Optional[str] = None
    bundle_id: Optional[str] = None
    mini_app_id: Optional[str] = None
    plugin_dev_version: Optional[str] = None
    plugin_id: Optional[str] = None
