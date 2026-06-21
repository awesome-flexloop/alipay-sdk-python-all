#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SeatInfo(AlipayModel):
    seat_class: Optional[str] = None
    seat_no: Optional[str] = None
