#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CallUserInfo(AlipayModel):
    amount_overdue: Optional[str] = None
    customer_name: Optional[str] = None
    order_code: Optional[str] = None
    phone_number: Optional[str] = None
    sign_url: Optional[str] = None
