#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.NRiskDeviceTagSnapshotExtInfo import NRiskDeviceTagSnapshotExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NRiskDeviceTagSnapshot(AlipayModel):
    device_type: Optional[str] = None
    ext_info: Optional[NRiskDeviceTagSnapshotExtInfo] = None
    tag_id: Optional[str] = None
