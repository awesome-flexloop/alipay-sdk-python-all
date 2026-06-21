#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ReceiverAddressInfo(AlipayModel):
    address: Optional[str] = None
    division_code: Optional[str] = None
    mobile: Optional[str] = None
    name: Optional[str] = None
    zip: Optional[str] = None
