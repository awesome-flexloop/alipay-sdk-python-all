#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CommodityInfoList import CommodityInfoList
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFinancialnetAuthCommoditySyncModel(AlipayModel):
    commodity_infos: Optional[List[CommodityInfoList]] = None
    out_order_no: Optional[str] = None
    platform_id: Optional[str] = None
