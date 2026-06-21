#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AssetFundInfo import AssetFundInfo
from alipay.aop.api.domain.AssetValidPeriod import AssetValidPeriod
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayAssetPointVoucherprodBenefittemplateCreateModel(AlipayModel):
    asset_type: Optional[str] = None
    auto_recharge: Optional[str] = None
    biz_dt: Optional[str] = None
    biz_from: Optional[str] = None
    biz_no: Optional[str] = None
    camp_id: Optional[str] = None
    fund_infos: Optional[List[AssetFundInfo]] = None
    name: Optional[str] = None
    partner_id: Optional[str] = None
    product_code: Optional[str] = None
    publish_end_time: Optional[str] = None
    valid_period: Optional[AssetValidPeriod] = None
