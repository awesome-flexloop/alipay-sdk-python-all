#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSpNdeviceWorkstatusQueryModel(AlipayModel):
    device_sn: Optional[str] = None
    device_type: Optional[str] = None
