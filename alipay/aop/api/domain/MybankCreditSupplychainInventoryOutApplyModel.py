#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InventoryInfo import InventoryInfo
from alipay.aop.api.domain.Member import Member
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditSupplychainInventoryOutApplyModel(AlipayModel):
    ar_no: Optional[str] = None
    asset_info_list: Optional[List[InventoryInfo]] = None
    customer: Optional[Member] = None
    out_order_no: Optional[str] = None
    request_id: Optional[str] = None
    sale_pd_code: Optional[str] = None
    trade_type: Optional[str] = None
