#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TransferCarUpdateData import TransferCarUpdateData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportCarsaleVehicleModifyModel(AlipayModel):
    car_data: Optional[List[TransferCarUpdateData]] = None
