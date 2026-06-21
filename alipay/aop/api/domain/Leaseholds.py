#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Leaseholds(AlipayModel):
    daily_rent_price: Optional[str] = None
    device_model_no: Optional[str] = None
    expected_lease_quantity: Optional[str] = None
    lease_asset_ids: Optional[str] = None
    month_rent_price: Optional[str] = None
