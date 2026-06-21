#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LeadsOrderInfo(AlipayModel):
    biz_type: Optional[str] = None
    camp_name: Optional[str] = None
    channel: Optional[str] = None
    city_name: Optional[str] = None
    contact_mobile: Optional[str] = None
    contact_name: Optional[str] = None
    create_time: Optional[str] = None
    ext_info: Optional[str] = None
    gift_name: Optional[str] = None
    is_answer: Optional[str] = None
    is_x_phone: Optional[str] = None
    item_name: Optional[str] = None
    memo: Optional[str] = None
    merchant_phone: Optional[str] = None
    reservation_record_id: Optional[str] = None
    scene_source: Optional[str] = None
    shop_city: Optional[str] = None
    shop_id: Optional[str] = None
    shop_name: Optional[str] = None
    status: Optional[str] = None
    x_phone_effect_end: Optional[str] = None
    x_phone_effect_start: Optional[str] = None
