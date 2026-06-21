#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.IotDeviceInfo import IotDeviceInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingShowwindowContentSyncModel(AlipayModel):
    device_info_list: Optional[List[IotDeviceInfo]] = None
    event_tag: Optional[str] = None
    source: Optional[str] = None
