#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RefundDetail import RefundDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeBatchRefundModel(AlipayModel):
    batch_no: Optional[str] = None
    batch_num: Optional[str] = None
    detail_data: Optional[List[RefundDetail]] = None
    refund_date: Optional[str] = None
    use_freeze_amount: Optional[str] = None
