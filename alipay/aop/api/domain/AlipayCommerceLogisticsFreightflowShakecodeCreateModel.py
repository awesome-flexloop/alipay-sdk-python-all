#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLogisticsFreightflowShakecodeCreateModel(AlipayModel):
    biz_scene: Optional[str] = None
    logistics_code: Optional[str] = None
    target_url: Optional[str] = None
