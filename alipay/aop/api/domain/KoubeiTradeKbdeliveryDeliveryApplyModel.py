#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.LogisticsExternalInfo import LogisticsExternalInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiTradeKbdeliveryDeliveryApplyModel(AlipayModel):
    attach: Optional[str] = None
    logistics_external_info: Optional[LogisticsExternalInfo] = None
    logistics_type: Optional[str] = None
    order_no: Optional[str] = None
    remark: Optional[str] = None
    request_id: Optional[str] = None
