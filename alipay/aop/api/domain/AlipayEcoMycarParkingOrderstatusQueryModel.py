#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarParkingOrderstatusQueryModel(AlipayModel):
    car_number: Optional[str] = None
    parking_id: Optional[str] = None
    sel_time: Optional[str] = None
    transaction_no: Optional[str] = None
