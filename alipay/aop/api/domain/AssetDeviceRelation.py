#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AssetDeviceRelation(AlipayModel):
    asset_id: Optional[str] = None
    device_ids: Optional[str] = None
    device_supply_code: Optional[str] = None
