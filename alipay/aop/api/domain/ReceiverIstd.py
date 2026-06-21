#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ReceiverIstd(AlipayModel):
    address: Optional[str] = None
    address_detail: Optional[str] = None
    city: Optional[str] = None
    coordinate_type: Optional[str] = None
    lat: Optional[str] = None
    lng: Optional[str] = None
    mobile_no: Optional[str] = None
    name: Optional[str] = None
