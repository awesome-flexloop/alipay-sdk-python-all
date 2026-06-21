#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MpcAddressInfo(AlipayModel):
    address_detail: Optional[str] = None
    address_id: Optional[str] = None
    division_code: Optional[str] = None
    receiver: Optional[str] = None
    receiver_phone: Optional[str] = None
    town_division_code: Optional[str] = None
