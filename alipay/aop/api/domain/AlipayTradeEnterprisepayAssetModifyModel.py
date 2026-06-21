#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AssetInfoForm import AssetInfoForm
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeEnterprisepayAssetModifyModel(AlipayModel):
    account_id: Optional[str] = None
    asset_info: Optional[AssetInfoForm] = None
    biz_scene: Optional[str] = None
    open_id: Optional[str] = None
    product_code: Optional[str] = None
    user_id: Optional[str] = None
