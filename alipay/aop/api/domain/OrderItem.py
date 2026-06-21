#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderItem(AlipayModel):
    address: Optional[str] = None
    brand_name: Optional[str] = None
    category: Optional[str] = None
    city: Optional[str] = None
    city_code: Optional[str] = None
    commodity_id: Optional[str] = None
    contacts: Optional[str] = None
    creator: Optional[str] = None
    expire_date: Optional[str] = None
    merchant_name: Optional[str] = None
    merchant_pid: Optional[str] = None
    mini_app_id: Optional[str] = None
    mini_app_name: Optional[str] = None
    online_time: Optional[str] = None
    open_id_model: Optional[str] = None
    order_status: Optional[str] = None
    phone_no: Optional[str] = None
    province: Optional[str] = None
    service_effect_date: Optional[str] = None
    service_expire_date: Optional[str] = None
    shop_id: Optional[str] = None
    shop_name: Optional[str] = None
    shop_status: Optional[str] = None
    status: Optional[str] = None
