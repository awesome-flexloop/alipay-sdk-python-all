#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RentAddress import RentAddress
from alipay.aop.api.domain.RentFile import RentFile
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentDeliveryExtInfo(AlipayModel):
    delivery_no: Optional[str] = None
    receive_address: Optional[RentAddress] = None
    received_pic: Optional[RentFile] = None
