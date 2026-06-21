#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ProfitSharing import ProfitSharing
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryPerformOrderRefundModel(AlipayModel):
    bill_no: Optional[str] = None
    is_sub_merchant: Optional[str] = None
    out_no: Optional[str] = None
    profit_sharing_list: Optional[List[ProfitSharing]] = None
    reason: Optional[str] = None
    refund_money: Optional[str] = None
    refund_scene: Optional[str] = None
    request_id: Optional[str] = None
    trade_no: Optional[str] = None
