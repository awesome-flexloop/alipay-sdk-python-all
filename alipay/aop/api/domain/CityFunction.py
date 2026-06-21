#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CityFunction(AlipayModel):
    city_code: Optional[str] = None
    city_name: Optional[str] = None
    function_type: Optional[str] = None
