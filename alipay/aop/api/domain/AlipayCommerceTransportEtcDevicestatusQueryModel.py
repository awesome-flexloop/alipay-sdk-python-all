#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportEtcDevicestatusQueryModel(AlipayModel):
    corp_id: Optional[str] = None
    plate_color: Optional[str] = None
    plate_no: Optional[str] = None
