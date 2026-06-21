#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemBo(AlipayModel):
    attribute: Optional[str] = None
    desc: Optional[str] = None
    logo: Optional[str] = None
    name: Optional[str] = None
    origin_price: Optional[str] = None
    price: Optional[str] = None
