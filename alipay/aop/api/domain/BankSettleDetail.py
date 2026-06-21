#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BankSettleDetail(AlipayModel):
    royalty_type: Optional[str] = None
    settle_amt: Optional[str] = None
