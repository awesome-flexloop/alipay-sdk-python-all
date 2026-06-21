#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CarbonJusticeQueryOpenapiDTO(AlipayModel):
    distance: Optional[str] = None
    open_id: Optional[str] = None
    pay_time: Optional[str] = None
    trip_type: Optional[str] = None
    user_id: Optional[str] = None
