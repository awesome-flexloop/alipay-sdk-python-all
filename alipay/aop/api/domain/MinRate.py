#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MinRate(AlipayModel):
    basis: Optional[str] = None
    breakfast_meal_count: Optional[str] = None
    cancel_policy: Optional[str] = None
    confirm_minutes: Optional[str] = None
    member: Optional[str] = None
    order_type: Optional[str] = None
    room_id: Optional[str] = None
