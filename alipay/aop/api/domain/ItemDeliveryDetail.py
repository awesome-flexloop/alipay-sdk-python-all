#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AssetItemVersion import AssetItemVersion
from alipay.aop.api.domain.OptionalItemInfo import OptionalItemInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemDeliveryDetail(AlipayModel):
    amount: Optional[str] = None
    assign_item_id: Optional[str] = None
    batch_no: Optional[str] = None
    item_version_info: Optional[AssetItemVersion] = None
    logistic_code: Optional[str] = None
    logistics_name: Optional[str] = None
    logistics_no: Optional[str] = None
    optional_item_infos: Optional[List[OptionalItemInfo]] = None
    voucher_time: Optional[str] = None
