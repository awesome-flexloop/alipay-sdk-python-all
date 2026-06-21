#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CardRechargeDetail(AlipayModel):
    order_no: Optional[str] = None
    recharge_fail_msg: Optional[str] = None
    recharge_fee: Optional[str] = None
    recharge_flow: Optional[str] = None
    recharge_status: Optional[str] = None
    recharge_time: Optional[str] = None
