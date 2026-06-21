#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleStdOrderFundSubSidyVO(AlipayModel):
    amount: Optional[str] = None
    pay_status: Optional[str] = None
    percent: Optional[str] = None
