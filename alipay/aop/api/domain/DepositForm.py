#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DepositForm(AlipayModel):
    amount: Optional[str] = None
    order_title: Optional[str] = None
    out_biz_no: Optional[str] = None
