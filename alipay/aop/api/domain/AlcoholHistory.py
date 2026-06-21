#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DrinkFrequency import DrinkFrequency
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlcoholHistory(AlipayModel):
    alcohol_abstinence: Optional[str] = None
    alcohol_type: Optional[str] = None
    drink_frequency: Optional[DrinkFrequency] = None
    drinking: Optional[str] = None
    drinking_time: Optional[str] = None
    drinking_time_unit: Optional[str] = None
    drinking_unit: Optional[str] = None
    last_drink: Optional[str] = None
