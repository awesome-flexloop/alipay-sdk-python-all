#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TravelerLogisticsInfo(AlipayModel):
    logistics_name: Optional[str] = None
    phone_no: Optional[str] = None
    tracking_no: Optional[str] = None
