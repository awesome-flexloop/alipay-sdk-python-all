#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AssetInfoCorrectionItem import AssetInfoCorrectionItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandAssetinfoCorrectionSyncModel(AlipayModel):
    asset_correction: Optional[AssetInfoCorrectionItem] = None
