#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TransferCarData import TransferCarData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportCarsaleVehicleAddModel(AlipayModel):
    car_data: Optional[List[TransferCarData]] = None
