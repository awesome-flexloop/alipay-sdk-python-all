#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiGoodsOrderSyncModel(AlipayModel):
    alipay_order_id: Optional[str] = None
    alipay_user_id: Optional[str] = None
    biz_item_id: Optional[str] = None
    biz_item_name: Optional[str] = None
    biz_src: Optional[str] = None
    biz_timestamp: Optional[str] = None
    city_code: Optional[str] = None
    gmt_active: Optional[str] = None
    gmt_expired: Optional[str] = None
    img_url: Optional[str] = None
    number: Optional[str] = None
    out_order_id: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_number: Optional[str] = None
    trade_amount: Optional[str] = None
    trade_dt: Optional[str] = None
    use_number: Optional[str] = None
