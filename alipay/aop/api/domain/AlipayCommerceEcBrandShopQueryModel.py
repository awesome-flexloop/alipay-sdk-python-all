#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcBrandShopQueryModel(AlipayModel):
    brand_id_list: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    shop_name: Optional[str] = None
