#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsScenePolicySurrenderApplyModel(AlipayModel):
    biz_data: Optional[str] = None
    policy_no: Optional[str] = None
    surrender_price_type: Optional[str] = None
    surrender_reason: Optional[str] = None
    surrender_time: Optional[str] = None
