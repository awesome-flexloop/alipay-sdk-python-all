#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Address import Address
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Shop(AlipayModel):
    address: Optional[Address] = None
    name: Optional[str] = None
    seller_id: Optional[str] = None
    type: Optional[str] = None
