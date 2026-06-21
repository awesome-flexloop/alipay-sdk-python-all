#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RefundRoyaltyResult import RefundRoyaltyResult
from alipay.aop.api.domain.RefundUnfreezeResult import RefundUnfreezeResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BatchRefundDetailResult(AlipayModel):
    batch_no: Optional[str] = None
    dback_status: Optional[str] = None
    est_bank_ack_time: Optional[str] = None
    est_bank_receipt_time: Optional[str] = None
    has_deposit_back: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_bank_name: Optional[str] = None
    refund_royaltys: Optional[List[RefundRoyaltyResult]] = None
    refund_suppl_amount: Optional[str] = None
    refund_suppl_result_code: Optional[str] = None
    rest_suppl_amount: Optional[str] = None
    result_code: Optional[str] = None
    trade_no: Optional[str] = None
    unfreeze_details: Optional[RefundUnfreezeResult] = None
