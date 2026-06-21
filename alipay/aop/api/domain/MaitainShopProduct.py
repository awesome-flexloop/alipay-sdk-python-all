#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MaitainShopProduct(AlipayModel):
    off_price: Optional[str] = None
    orig_price: Optional[str] = None
    out_privilege_id: Optional[str] = None
    out_shop_id: Optional[str] = None
    privilege_close_time: Optional[str] = None
    privilege_price: Optional[str] = None
    privilege_start_time: Optional[str] = None
    privilege_tags: Optional[str] = None
    product_desc: Optional[str] = None
    product_name: Optional[str] = None
    service_category_id: Optional[str] = None
    status: Optional[str] = None
