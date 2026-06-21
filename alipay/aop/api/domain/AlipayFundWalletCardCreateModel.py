#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CardAssetInfo import CardAssetInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundWalletCardCreateModel(AlipayModel):
    biz_scene: Optional[str] = None
    card_asset_info: Optional[CardAssetInfo] = None
    card_template_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    principal_id: Optional[str] = None
    principal_type: Optional[str] = None
    product_code: Optional[str] = None
