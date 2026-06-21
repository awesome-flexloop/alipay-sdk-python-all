#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OutletInfo(AlipayModel):
    insurance_direct_payment: Optional[str] = None
    outlet_address: Optional[str] = None
    outlet_code: Optional[str] = None
    outlet_distance: Optional[str] = None
    outlet_latitude: Optional[str] = None
    outlet_longitude: Optional[str] = None
    outlet_name: Optional[str] = None
    outlet_phone: Optional[str] = None
    outlet_time: Optional[str] = None
