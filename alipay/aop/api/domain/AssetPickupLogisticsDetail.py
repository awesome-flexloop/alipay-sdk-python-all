#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.LogisticsInfo import LogisticsInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AssetPickupLogisticsDetail(AlipayModel):
    assign_item_id: Optional[str] = None
    batch_no: Optional[str] = None
    logistics_infos: Optional[LogisticsInfo] = None
    pickup_status: Optional[str] = None
