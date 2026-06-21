#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudbaseFunctionLayerUnbindModel(AlipayModel):
    biz_app_id: Optional[str] = None
    biz_env_id: Optional[str] = None
    function_name: Optional[str] = None
    layer_name: Optional[str] = None
    layer_version_name: Optional[str] = None
