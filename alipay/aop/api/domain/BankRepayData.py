#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BankRepayData(AlipayModel):
    original_out_trade_no: Optional[str] = None
    original_trade_no: Optional[str] = None
