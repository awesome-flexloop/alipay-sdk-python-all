#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HouseBizInfo(AlipayModel):
    house_age: Optional[str] = None
    house_price: Optional[str] = None
    house_size: Optional[str] = None
    house_type: Optional[str] = None
    image_string: Optional[str] = None
    page_url: Optional[str] = None
