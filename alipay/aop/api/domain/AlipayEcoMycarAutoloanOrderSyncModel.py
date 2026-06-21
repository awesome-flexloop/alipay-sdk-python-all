#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CarLeasingOrder import CarLeasingOrder
from alipay.aop.api.domain.CarSubscriptionDeduction import CarSubscriptionDeduction
from alipay.aop.api.domain.CarSubscriptionOrder import CarSubscriptionOrder
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarAutoloanOrderSyncModel(AlipayModel):
    biz_status: Optional[str] = None
    item_id: Optional[str] = None
    leasing_order_info: Optional[CarLeasingOrder] = None
    occur_time: Optional[str] = None
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    out_biz_id: Optional[str] = None
    out_order_no: Optional[str] = None
    source_channel: Optional[str] = None
    subscription_deduction_info: Optional[CarSubscriptionDeduction] = None
    subscription_order_info: Optional[CarSubscriptionOrder] = None
    user_id: Optional[str] = None
