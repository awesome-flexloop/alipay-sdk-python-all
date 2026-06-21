#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataAiservicePriceoptimizerDataSyncModel(AlipayModel):
    algo_type: Optional[str] = None
    app_version: Optional[str] = None
    base_price: Optional[str] = None
    biz_time: Optional[str] = None
    card_id: Optional[str] = None
    city_code: Optional[str] = None
    ext_info: Optional[str] = None
    get_coupon_method: Optional[str] = None
    merchant_id: Optional[str] = None
    op_type: Optional[str] = None
    payment_price: Optional[str] = None
    payment_type: Optional[str] = None
    product_type: Optional[str] = None
    promo_price: Optional[str] = None
    promo_source: Optional[str] = None
    promo_type: Optional[str] = None
    scene_code: Optional[str] = None
    service_name: Optional[str] = None
    trace_id: Optional[str] = None
    trade_channel: Optional[str] = None
    unit_id: Optional[str] = None
    user_id: Optional[str] = None
    valid_time: Optional[str] = None
