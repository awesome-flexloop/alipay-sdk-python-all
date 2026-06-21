#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MsgParams(AlipayModel):
    bill_amount: Optional[str] = None
    company_name: Optional[str] = None
    expire_days: Optional[str] = None
    repay_date: Optional[str] = None
