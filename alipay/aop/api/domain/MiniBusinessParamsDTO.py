#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MiniBusinessParamsDTO(AlipayModel):
    actual_order_time: Optional[str] = None
    campus_card: Optional[str] = None
    card_type: Optional[str] = None
    enterprise_pay_amount: Optional[str] = None
    enterprise_pay_info: Optional[str] = None
    good_taxes: Optional[str] = None
