#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiPcreditbenefitOrderSyncModel(AlipayModel):
    alipay_order_id: Optional[str] = None
    alipay_user_id: Optional[str] = None
    biz_item_id: Optional[str] = None
    biz_timestamp: Optional[str] = None
    num: Optional[str] = None
    order_create: Optional[str] = None
    order_expire: Optional[str] = None
    order_status: Optional[str] = None
    outer_order_id: Optional[str] = None
    partner_id: Optional[str] = None
    trade_amount: Optional[str] = None
