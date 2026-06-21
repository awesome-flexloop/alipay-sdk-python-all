#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LinkedMallItemBaseSku(AlipayModel):
    can_sell: Optional[str] = None
    price_cent: Optional[str] = None
    sku_id: Optional[str] = None
    sku_pic_url: Optional[str] = None
    sku_title: Optional[str] = None
