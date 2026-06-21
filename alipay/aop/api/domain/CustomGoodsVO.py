#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CustomGoodsVO(AlipayModel):
    activity_price: Optional[str] = None
    image_id: Optional[str] = None
    original_price: Optional[str] = None
    tags: Optional[str] = None
    title: Optional[str] = None
    url: Optional[str] = None
