#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LayerBinding import LayerBinding
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudbaseFunctionLayerModifyModel(AlipayModel):
    bindings: Optional[List[LayerBinding]] = None
    biz_app_id: Optional[str] = None
    biz_env_id: Optional[str] = None
    function_name: Optional[str] = None
