#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ContinuousPlan(AlipayModel):
    continuous_finish_time: Optional[str] = None
    continuous_grace_time: Optional[str] = None
    continuous_start_time: Optional[str] = None
    currency: Optional[str] = None
    pay_trade_no: Optional[str] = None
    phase: Optional[str] = None
    plan_index: Optional[str] = None
    plan_no: Optional[str] = None
    premium: Optional[str] = None
    renewal_status: Optional[str] = None
