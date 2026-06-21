#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EtravelHotelSupplyRecipient(AlipayModel):
    city: Optional[str] = None
    dstrict: Optional[str] = None
    email: Optional[str] = None
    name: Optional[str] = None
    phone: Optional[str] = None
    postal_code: Optional[str] = None
    province: Optional[str] = None
    street: Optional[str] = None
