#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DefaultDeliverAddress(AlipayModel):
    address: Optional[str] = None
    area: Optional[str] = None
    city: Optional[str] = None
    fullname: Optional[str] = None
    mobile: Optional[str] = None
    prov: Optional[str] = None
