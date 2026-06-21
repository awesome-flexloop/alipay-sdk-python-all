#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TimeCardSimpleItemInfo(AlipayModel):
    desc: Optional[str] = None
    item_id: Optional[str] = None
    logo: Optional[str] = None
    original_price: Optional[str] = None
    price: Optional[str] = None
    times: Optional[str] = None
    title: Optional[str] = None
