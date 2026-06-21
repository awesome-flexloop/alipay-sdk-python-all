#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderBusinessInfo(AlipayModel):
    card_balance: Optional[str] = None
    card_name: Optional[str] = None
    cardid: Optional[str] = None
    consumption_amount: Optional[str] = None
    consumption_project: Optional[str] = None
    details: Optional[str] = None
    recharge_amount: Optional[str] = None
    recharge_time: Optional[str] = None
    refund_amount: Optional[str] = None
    reminder: Optional[str] = None
