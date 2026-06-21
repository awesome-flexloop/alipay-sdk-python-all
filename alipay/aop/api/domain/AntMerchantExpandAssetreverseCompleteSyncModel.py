#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AssetReverseDetail import AssetReverseDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandAssetreverseCompleteSyncModel(AlipayModel):
    asset_reverse_details: Optional[List[AssetReverseDetail]] = None
