#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StagePayPlanInfoDTO(AlipayModel):
    plan_buyout_price: Optional[str] = None
    plan_pay_no: Optional[str] = None
    plan_pay_price: Optional[str] = None
    plan_pay_time: Optional[str] = None
