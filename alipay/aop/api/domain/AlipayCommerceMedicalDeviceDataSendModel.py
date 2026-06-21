#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DetailVO import DetailVO
from alipay.aop.api.domain.StatisticVO import StatisticVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalDeviceDataSendModel(AlipayModel):
    details: Optional[List[DetailVO]] = None
    device_id: Optional[str] = None
    device_vendor: Optional[str] = None
    out_id: Optional[str] = None
    statistics: Optional[List[StatisticVO]] = None
