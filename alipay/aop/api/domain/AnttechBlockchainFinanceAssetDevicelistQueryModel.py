#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinanceAssetDevicelistQueryModel(AlipayModel):
    asset_owner: Optional[str] = None
    device_id: Optional[str] = None
    device_supply_type: Optional[str] = None
