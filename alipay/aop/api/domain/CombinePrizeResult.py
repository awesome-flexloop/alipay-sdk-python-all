#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SubPrizeResult import SubPrizeResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CombinePrizeResult(AlipayModel):
    activity_id: Optional[str] = None
    activity_order_id: Optional[str] = None
    combine_prize_status: Optional[str] = None
    discount_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    sub_prize_result_list: Optional[List[SubPrizeResult]] = None
    total_amount: Optional[str] = None
