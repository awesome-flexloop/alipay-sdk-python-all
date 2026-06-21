#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PsbHotelInfo(AlipayModel):
    license_key: Optional[str] = None
    psb_code: Optional[str] = None
    psb_hotel_id: Optional[str] = None
