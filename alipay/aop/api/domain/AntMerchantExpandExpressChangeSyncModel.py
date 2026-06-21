#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AssetLogisticsRecord import AssetLogisticsRecord
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandExpressChangeSyncModel(AlipayModel):
    asset_logistics_record: Optional[AssetLogisticsRecord] = None
