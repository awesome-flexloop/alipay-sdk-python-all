#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CategoryRiskInfoApiConfig(AlipayModel):
    category_code: Optional[str] = None
    category_name: Optional[str] = None
    global_orders_limit_number: Optional[str] = None
    global_quota_switch: Optional[str] = None
    part_deposit_switch: Optional[str] = None
    risk_policy: Optional[str] = None
    score: Optional[str] = None
