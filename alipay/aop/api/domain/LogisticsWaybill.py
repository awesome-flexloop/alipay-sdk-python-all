#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OrderMediaInfo import OrderMediaInfo
from alipay.aop.api.domain.WaybillStep import WaybillStep
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LogisticsWaybill(AlipayModel):
    additional_reason: Optional[str] = None
    logistics_code: Optional[str] = None
    logistics_media_list: Optional[List[OrderMediaInfo]] = None
    return_delivery_type: Optional[str] = None
    status: Optional[str] = None
    steps: Optional[List[WaybillStep]] = None
    waybill_no: Optional[str] = None
