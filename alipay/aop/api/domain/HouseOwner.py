#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HouseOwner(AlipayModel):
    house_cert_no: Optional[str] = None
    house_cert_type: Optional[str] = None
    name: Optional[str] = None
