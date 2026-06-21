#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SolutionSiteInfo import SolutionSiteInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeSolutionprodMerchantupgradeApplyModel(AlipayModel):
    back_url: Optional[str] = None
    back_url_type: Optional[str] = None
    city_name: Optional[str] = None
    current_merchant_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    province_name: Optional[str] = None
    service: Optional[str] = None
    sites: Optional[List[SolutionSiteInfo]] = None
    smid: Optional[str] = None
    solution_code: Optional[str] = None
    target_merchant_type: Optional[str] = None
