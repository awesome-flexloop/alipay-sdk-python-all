#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ParamExtInfo import ParamExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLogisticsWaybillMinimctSyncModel(AlipayModel):
    logistics_code: Optional[str] = None
    merchant_ext_info: Optional[List[ParamExtInfo]] = None
    receiver_mobile: Optional[str] = None
    waybill_no: Optional[str] = None
