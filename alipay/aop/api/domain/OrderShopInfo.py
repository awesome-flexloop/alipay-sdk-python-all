#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OrderExtInfo import OrderExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderShopInfo(AlipayModel):
    address: Optional[str] = None
    alipay_shop_id: Optional[str] = None
    ext_info: Optional[List[OrderExtInfo]] = None
    merchant_shop_id: Optional[str] = None
    merchant_shop_link_page: Optional[str] = None
    name: Optional[str] = None
    phone_num: Optional[str] = None
    type: Optional[str] = None
