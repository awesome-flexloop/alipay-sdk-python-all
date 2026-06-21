#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ShopItemInfo(AlipayModel):
    address: Optional[str] = None
    category: Optional[str] = None
    content: Optional[str] = None
    detail_url: Optional[str] = None
    floor: Optional[str] = None
    id: Optional[str] = None
    mini_app_id: Optional[str] = None
    open_time: Optional[str] = None
    operate_time: Optional[str] = None
    shop_grade: Optional[str] = None
    shop_name: Optional[str] = None
    shop_phone_no: Optional[str] = None
    shop_url: Optional[str] = None
    status: Optional[str] = None
    tags: Optional[str] = None
    title: Optional[str] = None
    total_sale_number: Optional[str] = None
