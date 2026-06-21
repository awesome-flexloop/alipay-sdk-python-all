#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ShopReportProgressInfo import ShopReportProgressInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasTravelShopReportCallbackModel(AlipayModel):
    data_version: Optional[str] = None
    out_shop_id: Optional[str] = None
    progress_info: Optional[ShopReportProgressInfo] = None
    result_code: Optional[str] = None
    result_message: Optional[str] = None
    result_status: Optional[str] = None
