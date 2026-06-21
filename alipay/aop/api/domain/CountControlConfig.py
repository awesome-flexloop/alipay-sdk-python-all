#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CountControlConfig(AlipayModel):
    day_count: Optional[str] = None
    dimension: Optional[str] = None
    domain_type: Optional[str] = None
    life_count: Optional[str] = None
    month_count: Optional[str] = None
    week_count: Optional[str] = None
    year_count: Optional[str] = None
