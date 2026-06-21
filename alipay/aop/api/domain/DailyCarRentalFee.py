#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DailyCarRentalFee(AlipayModel):
    rent_fee: Optional[str] = None
    rental_date: Optional[str] = None
