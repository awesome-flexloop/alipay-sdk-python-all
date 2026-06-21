#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BookingLimit(AlipayModel):
    breakfast_policy: Optional[str] = None
    children_policy: Optional[str] = None
    pet_info: Optional[str] = None
    time: Optional[str] = None
