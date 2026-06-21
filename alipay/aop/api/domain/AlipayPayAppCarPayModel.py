#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPayAppCarPayModel(AlipayModel):
    out_trade_no: Optional[str] = None
    qr_code: Optional[str] = None
    subject: Optional[str] = None
    total_amount: Optional[str] = None
