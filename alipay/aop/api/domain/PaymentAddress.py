#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaymentAddress(AlipayModel):
    city: Optional[str] = None
    country: Optional[str] = None
    detail: Optional[str] = None
    state: Optional[str] = None
    zip_code: Optional[str] = None
