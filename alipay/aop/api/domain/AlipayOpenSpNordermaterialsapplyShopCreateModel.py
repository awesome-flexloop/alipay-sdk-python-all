#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSpNordermaterialsapplyShopCreateModel(AlipayModel):
    apply_id: Optional[str] = None
    area: Optional[str] = None
    area_code: Optional[str] = None
    city: Optional[str] = None
    city_code: Optional[str] = None
    delivery_address: Optional[str] = None
    detail_address: Optional[str] = None
    merchant_name: Optional[str] = None
    order_app_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    province: Optional[str] = None
    province_code: Optional[str] = None
    rebate_pid: Optional[str] = None
    receiver_name: Optional[str] = None
    receiver_phone: Optional[str] = None
    shop_id: Optional[str] = None
    shop_name: Optional[str] = None
