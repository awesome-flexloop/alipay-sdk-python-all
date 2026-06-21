#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PolicyDetail(AlipayModel):
    deduct_amount: Optional[str] = None
    deduct_type: Optional[str] = None
    desc: Optional[str] = None
    money_base: Optional[str] = None
    time_base: Optional[str] = None
    time_base_type: Optional[str] = None
