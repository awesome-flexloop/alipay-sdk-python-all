#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CarSubscriptionDeduction import CarSubscriptionDeduction
from alipay.aop.api.domain.CarSubscriptionOrder import CarSubscriptionOrder
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarSubscriptionOrderSyncModel(AlipayModel):
    biz_status: Optional[str] = None
    deduction_info: Optional[CarSubscriptionDeduction] = None
    item_id: Optional[str] = None
    occur_time: Optional[str] = None
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    order_info: Optional[CarSubscriptionOrder] = None
    out_biz_id: Optional[str] = None
    out_order_no: Optional[str] = None
    source_channel: Optional[str] = None
    user_id: Optional[str] = None
