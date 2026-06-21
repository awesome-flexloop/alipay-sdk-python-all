#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbasePassportHuaweimpCreateModel(AlipayModel):
    credential: Optional[str] = None
    customer_id: Optional[str] = None
    customer_name: Optional[str] = None
    email: Optional[str] = None
    mobile_phone: Optional[str] = None
