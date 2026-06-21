#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FundItemAOPModel import FundItemAOPModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BatchFundItemAOPModel(AlipayModel):
    batch_no: Optional[str] = None
    dback_refundtobank_processing_batch_amount: Optional[str] = None
    dback_refundtobank_success_batch_amount: Optional[str] = None
    fund_item_list: Optional[List[FundItemAOPModel]] = None
    gmt_biz_create_date: Optional[str] = None
    order_id: Optional[str] = None
    total_amount: Optional[str] = None
    total_amount_with_service_fee: Optional[str] = None
