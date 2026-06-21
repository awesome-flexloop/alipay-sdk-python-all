#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.LogisticsInfo import LogisticsInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandDeliveryLogisticsSyncModel(AlipayModel):
    assign_item_id: Optional[str] = None
    logistics_info: Optional[LogisticsInfo] = None
