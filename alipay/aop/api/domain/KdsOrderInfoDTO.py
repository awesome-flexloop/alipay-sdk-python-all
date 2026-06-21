#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KdsOrderInfoDTO(AlipayModel):
    biz_product: Optional[str] = None
    cook_time: Optional[str] = None
    dinner_area: Optional[str] = None
    dinner_no: Optional[str] = None
    dinner_type: Optional[str] = None
    ext_info: Optional[str] = None
    memo: Optional[str] = None
    mobile: Optional[str] = None
    order_no: Optional[str] = None
    order_time: Optional[str] = None
    out_order_info: Optional[str] = None
    out_order_no: Optional[str] = None
    partner_id: Optional[str] = None
    pay_style: Optional[str] = None
    schedule_time: Optional[str] = None
    shop_id: Optional[str] = None
    take_channel: Optional[str] = None
    user_id: Optional[str] = None
