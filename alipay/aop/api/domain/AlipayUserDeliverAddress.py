#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserDeliverAddress(AlipayModel):
    address: Optional[str] = None
    address_code: Optional[str] = None
    default_deliver_address: Optional[str] = None
    deliver_area: Optional[str] = None
    deliver_city: Optional[str] = None
    deliver_fullname: Optional[str] = None
    deliver_mobile: Optional[str] = None
    deliver_phone: Optional[str] = None
    deliver_province: Optional[str] = None
    zip: Optional[str] = None
