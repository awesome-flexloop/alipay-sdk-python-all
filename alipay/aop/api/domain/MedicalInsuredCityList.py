#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MedicalInsuredCityList(AlipayModel):
    city_code: Optional[str] = None
    ins_city_code: Optional[str] = None
    ins_city_name: Optional[str] = None
    is_default_city: Optional[str] = None
