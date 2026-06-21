#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreditpaySubquota(AlipayModel):
    available_amt: Optional[str] = None
    quota_type: Optional[str] = None
    total_amt: Optional[str] = None
