#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RefundRuleDetail(AlipayModel):
    absolute_date: Optional[str] = None
    deduct_base_type: Optional[str] = None
    deduct_percent: Optional[str] = None
    relative_date_type: Optional[str] = None
    relative_minute: Optional[str] = None
