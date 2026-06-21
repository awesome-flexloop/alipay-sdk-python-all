#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DriverCarInfo import DriverCarInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportTaxiDrivercarinfoSendModel(AlipayModel):
    driver_car_info_list: Optional[List[DriverCarInfo]] = None
    request_time: Optional[str] = None
