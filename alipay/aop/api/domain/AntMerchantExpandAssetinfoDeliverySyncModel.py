#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AssetInfoItem import AssetInfoItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandAssetinfoDeliverySyncModel(AlipayModel):
    asset_infos: Optional[List[AssetInfoItem]] = None
