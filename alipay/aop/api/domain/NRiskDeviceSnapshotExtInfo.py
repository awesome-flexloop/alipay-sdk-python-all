#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NRiskDeviceSnapshotExtInfo(AlipayModel):
    bind_out_poi_id: Optional[str] = None
    bind_out_poi_name: Optional[str] = None
