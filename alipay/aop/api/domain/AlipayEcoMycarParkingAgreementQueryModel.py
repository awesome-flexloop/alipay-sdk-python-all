#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarParkingAgreementQueryModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    car_number: Optional[str] = None
    open_id: Optional[str] = None
    parking_id: Optional[str] = None
    plate_color: Optional[str] = None
    ver: Optional[str] = None
