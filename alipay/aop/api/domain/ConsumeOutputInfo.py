#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ConsumeOutputInfo(AlipayModel):
    bill_no: Optional[str] = None
    category_name: Optional[str] = None
    consume_amount: Optional[str] = None
    consume_date: Optional[str] = None
    consume_title: Optional[str] = None
    payee_name: Optional[str] = None
