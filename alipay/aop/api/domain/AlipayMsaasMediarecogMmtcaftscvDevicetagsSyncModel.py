#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DeviceLabelInfo import DeviceLabelInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMsaasMediarecogMmtcaftscvDevicetagsSyncModel(AlipayModel):
    device_id: Optional[str] = None
    device_label_infos: Optional[List[DeviceLabelInfo]] = None
