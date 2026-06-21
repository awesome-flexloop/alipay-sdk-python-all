#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LogisticsInfo import LogisticsInfo
from alipay.aop.api.domain.OptionalItemInfo import OptionalItemInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AssetDeliveryDetail(AlipayModel):
    amount: Optional[str] = None
    assign_item_id: Optional[str] = None
    batch_no: Optional[str] = None
    ext_info: Optional[str] = None
    logistics_infos: Optional[List[LogisticsInfo]] = None
    optional_item_infos: Optional[List[OptionalItemInfo]] = None
    voucher_time: Optional[str] = None
