#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PaymentPlanItemDTO import PaymentPlanItemDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaymentPlanDTO(AlipayModel):
    pay_on_percent: Optional[str] = None
    payment_name: Optional[str] = None
    payment_plan_item_list: Optional[List[PaymentPlanItemDTO]] = None
    payment_type: Optional[str] = None
    purchase_order_id: Optional[str] = None
