#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarViolationCityPushModel(AlipayModel):
    city_code: Optional[str] = None
    push_type: Optional[str] = None
    service_status: Optional[str] = None
