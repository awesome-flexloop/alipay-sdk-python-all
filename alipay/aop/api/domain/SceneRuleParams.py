#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SceneRuleParams(AlipayModel):
    discount_period: Optional[str] = None
    low_price_period: Optional[str] = None
