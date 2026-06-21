#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ReceiverAddressInfoDTO(AlipayModel):
    receiver_address: Optional[str] = None
    receiver_division_code: Optional[str] = None
    receiver_mobile: Optional[str] = None
    receiver_name: Optional[str] = None
    receiver_zip: Optional[str] = None
