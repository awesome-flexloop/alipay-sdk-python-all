#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SettleDetailResponse import SettleDetailResponse
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SettleOrderResponse(AlipayModel):
    deduction_order_id: Optional[str] = None
    settle_detail_response_list: Optional[List[SettleDetailResponse]] = None
    settle_fail_reason: Optional[str] = None
    settle_fail_times: Optional[str] = None
    settle_order_id: Optional[str] = None
    settle_status: Optional[str] = None
