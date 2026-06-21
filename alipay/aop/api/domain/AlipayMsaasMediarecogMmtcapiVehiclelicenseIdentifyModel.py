#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMsaasMediarecogMmtcapiVehiclelicenseIdentifyModel(AlipayModel):
    image: Optional[str] = None
    side: Optional[str] = None
    type: Optional[str] = None
