#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AssetReverseItemDetail import AssetReverseItemDetail
from alipay.aop.api.domain.LogisticsInfo import LogisticsInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AssetReverseSupplierApplyExpressSnDetails(AlipayModel):
    apply_count: Optional[str] = None
    asset_reverse_item_details: Optional[List[AssetReverseItemDetail]] = None
    logistics_infos: Optional[LogisticsInfo] = None
    sn_records: Optional[str] = None
