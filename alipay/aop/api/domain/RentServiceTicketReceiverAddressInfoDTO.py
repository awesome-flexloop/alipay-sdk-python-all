#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentServiceTicketReceiverAddressInfoDTO(AlipayModel):
    city: Optional[str] = None
    detailed_address: Optional[str] = None
    district: Optional[str] = None
    province: Optional[str] = None
    receiver_name: Optional[str] = None
    tel_number: Optional[str] = None
