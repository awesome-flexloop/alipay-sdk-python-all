#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OpenApiValidStrategy import OpenApiValidStrategy
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeCreditProductSignModel(AlipayModel):
    ext_info: Optional[str] = None
    open_id: Optional[str] = None
    scene_code: Optional[str] = None
    user_id: Optional[str] = None
    valid_strategy: Optional[OpenApiValidStrategy] = None
