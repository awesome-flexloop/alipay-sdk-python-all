#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsAddressee(AlipayModel):
    address: Optional[str] = None
    address_code: Optional[str] = None
    area: Optional[str] = None
    city: Optional[str] = None
    email: Optional[str] = None
    mobile: Optional[str] = None
    name: Optional[str] = None
    phone: Optional[str] = None
    province: Optional[str] = None
    zip: Optional[str] = None
