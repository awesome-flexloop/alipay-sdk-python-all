#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TransferInfo(AlipayModel):
    transfer_airport: Optional[str] = None
    transfer_airport_name: Optional[str] = None
    transfer_city: Optional[str] = None
    transfer_city_name: Optional[str] = None
    transfer_time: Optional[str] = None
