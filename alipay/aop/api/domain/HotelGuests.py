#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HotelGuests(AlipayModel):
    guest_name: Optional[str] = None
    member_level: Optional[str] = None
    telephone: Optional[str] = None
