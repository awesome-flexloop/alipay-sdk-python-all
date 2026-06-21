#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenServicemarketOrderSyncModel(AlipayModel):
    actual_amount: Optional[str] = None
    consumer_uid: Optional[str] = None
    coupon_amount: Optional[str] = None
    discount_amount: Optional[str] = None
    fin_tech_order_no: Optional[str] = None
    fin_tech_product_code: Optional[str] = None
    gmt_modified: Optional[str] = None
    order_status: Optional[str] = None
    order_time: Optional[str] = None
    order_type: Optional[str] = None
    original_amount: Optional[str] = None
    out_biz_no: Optional[str] = None
