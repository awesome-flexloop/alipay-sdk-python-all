#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RefundActivityInfo import RefundActivityInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingActivityOrderRefundModel(AlipayModel):
    buyer_id: Optional[str] = None
    buyer_open_id: Optional[str] = None
    order_no: Optional[str] = None
    out_biz_no: Optional[str] = None
    refund_activity_info_list: Optional[List[RefundActivityInfo]] = None
    refund_type: Optional[str] = None
