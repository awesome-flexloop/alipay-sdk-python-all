#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DeviceData import DeviceData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommercePropertyDeviceDataSyncModel(AlipayModel):
    list: Optional[List[DeviceData]] = None
