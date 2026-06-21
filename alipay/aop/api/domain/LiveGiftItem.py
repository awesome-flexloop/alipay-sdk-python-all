#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LiveGiftItem(AlipayModel):
    icon: Optional[str] = None
    id: Optional[str] = None
    name: Optional[str] = None
    price: Optional[str] = None
    type: Optional[str] = None
