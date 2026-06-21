#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleDeliveryVO(AlipayModel):
    actual_time: Optional[str] = None
    delivery_status: Optional[str] = None
    delivery_type: Optional[str] = None
    end_time: Optional[str] = None
    logistic_bill_no: Optional[str] = None
    logistic_platform: Optional[str] = None
    staff_phone: Optional[str] = None
    start_time: Optional[str] = None
    user_address: Optional[str] = None
    user_phone: Optional[str] = None
