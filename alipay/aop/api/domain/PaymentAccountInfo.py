#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaymentAccountInfo(AlipayModel):
    account_name: Optional[str] = None
    account_no: Optional[str] = None
    account_type: Optional[str] = None
    amount: Optional[str] = None
    content: Optional[str] = None
