#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantChargingRule(AlipayModel):
    amount: Optional[str] = None
    charging_mode: Optional[str] = None
    principal_id: Optional[str] = None
    principal_type: Optional[str] = None
