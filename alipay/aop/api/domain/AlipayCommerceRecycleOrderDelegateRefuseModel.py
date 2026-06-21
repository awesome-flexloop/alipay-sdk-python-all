#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRecycleOrderDelegateRefuseModel(AlipayModel):
    delegate_type: Optional[str] = None
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    reason: Optional[str] = None
    reason_code: Optional[str] = None
    user_address: Optional[str] = None
    user_area: Optional[str] = None
    user_city: Optional[str] = None
    user_id: Optional[str] = None
    user_phone: Optional[str] = None
    user_province: Optional[str] = None
