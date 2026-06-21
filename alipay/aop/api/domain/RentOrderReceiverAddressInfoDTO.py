#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentOrderReceiverAddressInfoDTO(AlipayModel):
    detailed_address: Optional[str] = None
    receiver_name: Optional[str] = None
    tel_number: Optional[str] = None
