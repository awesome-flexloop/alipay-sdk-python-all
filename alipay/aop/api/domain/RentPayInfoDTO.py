#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentPayInfoDTO(AlipayModel):
    act_pay_amount: Optional[str] = None
    act_pay_time: Optional[str] = None
    fund_type: Optional[str] = None
    period: Optional[str] = None
    promo_amount: Optional[str] = None
    stage: Optional[str] = None
