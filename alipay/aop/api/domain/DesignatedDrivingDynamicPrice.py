#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DesignatedDrivingDynamicPrice(AlipayModel):
    dynamic_fee: Optional[str] = None
    dynamic_rate: Optional[str] = None
    dynamic_reason: Optional[str] = None
    dynamic_title: Optional[str] = None
    fee_max: Optional[str] = None
    fee_type: Optional[str] = None
