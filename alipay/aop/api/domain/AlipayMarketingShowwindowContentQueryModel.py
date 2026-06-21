#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.IotQueryDeviceInfo import IotQueryDeviceInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingShowwindowContentQueryModel(AlipayModel):
    device_info_list: Optional[List[IotQueryDeviceInfo]] = None
    query_date: Optional[str] = None
    source: Optional[str] = None
