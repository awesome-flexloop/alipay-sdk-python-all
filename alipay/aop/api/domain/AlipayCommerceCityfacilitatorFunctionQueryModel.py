#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceCityfacilitatorFunctionQueryModel(AlipayModel):
    city_code: Optional[str] = None
    device_code: Optional[str] = None
