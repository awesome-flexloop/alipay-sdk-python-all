#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemStoreDTO(AlipayModel):
    brand_name: Optional[str] = None
    category_name: Optional[str] = None
    store_address: Optional[str] = None
    store_id: Optional[str] = None
    store_logo: Optional[str] = None
    store_name: Optional[str] = None
