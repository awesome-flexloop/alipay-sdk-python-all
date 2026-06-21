#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineProviderDeviceTradeQueryModel(AlipayModel):
    device_sn: Optional[str] = None
    end_date: Optional[str] = None
    smid: Optional[str] = None
    start_date: Optional[str] = None
