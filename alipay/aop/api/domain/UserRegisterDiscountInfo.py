#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserRegisterDiscountInfo(AlipayModel):
    register_time: Optional[str] = None
    user_remaining_discount_count: Optional[str] = None
    user_total_discount_count: Optional[str] = None
    user_total_use_discount_amount: Optional[str] = None
