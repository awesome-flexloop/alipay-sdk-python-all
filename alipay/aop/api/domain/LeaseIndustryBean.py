#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LeaseIndustryBean(AlipayModel):
    available_city_list: Optional[str] = None
    deposit_amount: Optional[str] = None
    fresh_degree: Optional[str] = None
    rental_date: Optional[str] = None
    rental_free: Optional[str] = None
    shipment_rate: Optional[str] = None
    shipments: Optional[str] = None
