#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AssetFundDTO import AssetFundDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingAssetFundRefundModel(AlipayModel):
    asset_fund_infos: Optional[List[AssetFundDTO]] = None
    asset_id_type: Optional[str] = None
    asset_type: Optional[str] = None
    biz_dt: Optional[str] = None
    biz_info: Optional[str] = None
    biz_no: Optional[str] = None
    fund_scene: Optional[str] = None
    open_id: Optional[str] = None
    use_order_id: Optional[str] = None
    user_id: Optional[str] = None
