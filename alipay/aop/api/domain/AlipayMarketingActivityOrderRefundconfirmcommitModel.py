#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RefundConfirmCommitActivityInfo import RefundConfirmCommitActivityInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingActivityOrderRefundconfirmcommitModel(AlipayModel):
    buyer_id: Optional[str] = None
    buyer_open_id: Optional[str] = None
    order_no: Optional[str] = None
    refund_confirm_commit_activity_info_list: Optional[List[RefundConfirmCommitActivityInfo]] = None
    refund_type: Optional[str] = None
