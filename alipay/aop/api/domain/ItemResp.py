#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemResp(AlipayModel):
    category: Optional[str] = None
    has_recive: Optional[str] = None
    icon: Optional[str] = None
    image: Optional[str] = None
    item_id: Optional[str] = None
    meaning: Optional[str] = None
    org_price: Optional[str] = None
    price: Optional[str] = None
    shop_id: Optional[str] = None
    summary: Optional[str] = None
    tags: Optional[str] = None
    tips: Optional[str] = None
    title: Optional[str] = None
    type: Optional[str] = None
    url: Optional[str] = None
