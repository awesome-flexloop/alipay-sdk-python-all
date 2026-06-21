#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BankActivityInfo(AlipayModel):
    bind_card: Optional[str] = None
    card_name: Optional[str] = None
    discount_desc: Optional[str] = None
    logo: Optional[str] = None
