#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FundSettleInfo import FundSettleInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationTimescardProductApplyModel(AlipayModel):
    biz_from: Optional[str] = None
    isv_partner_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    partner_id: Optional[str] = None
    product_code: Optional[str] = None
    scene_code: Optional[str] = None
    settle_info: Optional[FundSettleInfo] = None
