#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AmountItem(AlipayModel):
    balance_amount: Optional[str] = None
    currency: Optional[str] = None
    frozen_balance_amount: Optional[str] = None
