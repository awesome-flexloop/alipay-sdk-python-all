#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.QualityDetectDetail import QualityDetectDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandQualityAssetproduceDetectModel(AlipayModel):
    amount: Optional[str] = None
    assign_item_id: Optional[str] = None
    quality_detect_detail: Optional[List[QualityDetectDetail]] = None
