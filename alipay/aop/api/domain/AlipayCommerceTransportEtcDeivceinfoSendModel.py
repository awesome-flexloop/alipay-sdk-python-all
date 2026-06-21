#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EtcDeviceMsgInfo import EtcDeviceMsgInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportEtcDeivceinfoSendModel(AlipayModel):
    device_info: Optional[EtcDeviceMsgInfo] = None
    event_type: Optional[str] = None
