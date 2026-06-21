#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BFActivityFundInfo import BFActivityFundInfo
from alipay.aop.api.domain.BFActivityFundInfoNew import BFActivityFundInfoNew
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BFActivityOpenApiInfo(AlipayModel):
    activity_fund_infos: Optional[List[BFActivityFundInfo]] = None
    activity_fund_infos_new: Optional[List[BFActivityFundInfoNew]] = None
    aggr_id: Optional[str] = None
    available: Optional[str] = None
    gmt_active: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_expired: Optional[str] = None
    id: Optional[str] = None
    name: Optional[str] = None
    partner_id: Optional[str] = None
    pc_id: Optional[str] = None
    product_id: Optional[str] = None
    product_type: Optional[str] = None
    rate_version: Optional[str] = None
