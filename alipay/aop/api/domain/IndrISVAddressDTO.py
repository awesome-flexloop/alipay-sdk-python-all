#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IndrISVAddressDTO(AlipayModel):
    address_1: Optional[str] = None
    address_2: Optional[str] = None
    city: Optional[str] = None
    city_code: Optional[str] = None
    region: Optional[str] = None
    state: Optional[str] = None
    state_code: Optional[str] = None
    zip_code: Optional[str] = None
