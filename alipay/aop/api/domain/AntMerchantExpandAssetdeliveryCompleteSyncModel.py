#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AssetDeliveryDetail import AssetDeliveryDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandAssetdeliveryCompleteSyncModel(AlipayModel):
    asset_delivery_details: Optional[List[AssetDeliveryDetail]] = None
