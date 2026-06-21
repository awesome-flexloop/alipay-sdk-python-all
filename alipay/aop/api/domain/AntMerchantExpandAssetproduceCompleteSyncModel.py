#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemDeliveryDetail import ItemDeliveryDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandAssetproduceCompleteSyncModel(AlipayModel):
    asset_produce_details: Optional[List[ItemDeliveryDetail]] = None
