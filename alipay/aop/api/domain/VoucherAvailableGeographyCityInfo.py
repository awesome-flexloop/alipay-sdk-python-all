#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherAvailableGeographyCityInfo(AlipayModel):
    all_city: Optional[str] = None
    available_city_codes: Optional[str] = None
