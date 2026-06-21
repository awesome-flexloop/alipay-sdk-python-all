#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EtcDeviceTripInfo import EtcDeviceTripInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportEtcDevicetripSendModel(AlipayModel):
    card_no: Optional[str] = None
    device_no: Optional[str] = None
    trip_ino: Optional[EtcDeviceTripInfo] = None
