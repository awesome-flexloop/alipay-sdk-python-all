#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MiniReceiverAddressInfoDTO(AlipayModel):
    address: Optional[str] = None
    area: Optional[str] = None
    city: Optional[str] = None
    detailed_address: Optional[str] = None
    province: Optional[str] = None
    receiver_division_code: Optional[str] = None
    receiver_name: Optional[str] = None
    receiver_zip: Optional[str] = None
    tel_number: Optional[str] = None
