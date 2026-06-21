#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PaymentAddress import PaymentAddress
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Shipping(AlipayModel):
    receiver_address: Optional[PaymentAddress] = None
    receiver_email: Optional[str] = None
    receiver_name: Optional[str] = None
    receiver_phone_no: Optional[str] = None
