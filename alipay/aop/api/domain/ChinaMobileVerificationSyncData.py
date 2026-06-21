#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ChinaMobileVerificationSyncData(AlipayModel):
    channel_order_id: Optional[str] = None
    comment: Optional[str] = None
    coupon: Optional[str] = None
    create_time: Optional[str] = None
    discount_amount: Optional[str] = None
    mid: Optional[str] = None
    order_item_id: Optional[str] = None
    phone: Optional[str] = None
    real_amount: Optional[str] = None
    retain: Optional[str] = None
    sku_id: Optional[str] = None
    source: Optional[str] = None
    status: Optional[str] = None
    store_id: Optional[str] = None
    total_amount: Optional[str] = None
    verification_id: Optional[str] = None
    verification_skucode: Optional[str] = None
