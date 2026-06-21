#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DtBankRandomRangeInfo(AlipayModel):
    max_amount: Optional[str] = None
    min_amount: Optional[str] = None
    percentage: Optional[str] = None
