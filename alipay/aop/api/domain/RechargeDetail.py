#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RechargeDetail(AlipayModel):
    amount: Optional[str] = None
    assetamount: Optional[str] = None
    orderno: Optional[str] = None
    outorderno: Optional[str] = None
