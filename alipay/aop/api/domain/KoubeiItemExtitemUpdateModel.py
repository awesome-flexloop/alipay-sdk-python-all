#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiItemExtitemUpdateModel(AlipayModel):
    brand_code: Optional[str] = None
    category_code: Optional[str] = None
    count: Optional[str] = None
    country: Optional[str] = None
    description: Optional[str] = None
    id: Optional[str] = None
    item_code: Optional[str] = None
    picture: Optional[str] = None
    price: Optional[str] = None
    specification: Optional[str] = None
    title: Optional[str] = None
