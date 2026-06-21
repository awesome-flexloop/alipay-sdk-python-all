#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AssetResult import AssetResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandAssetdeliveryAssignSyncModel(AlipayModel):
    delivery_results: Optional[List[AssetResult]] = None
