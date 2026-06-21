#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EcomRefundDisputeDTO(AlipayModel):
    accident_address: Optional[str] = None
    accident_desc: Optional[str] = None
    accident_type: Optional[str] = None
    accident_type_detail: Optional[str] = None
    buyer_id: Optional[str] = None
    buyer_logistic_company_code: Optional[str] = None
    buyer_logistic_company_name: Optional[str] = None
    buyer_logistic_no: Optional[str] = None
    case_time: Optional[str] = None
    end_time: Optional[str] = None
    goods_needs: Optional[str] = None
    goods_status: Optional[str] = None
    order_id: Optional[str] = None
    reason_code: Optional[str] = None
    reason_text: Optional[str] = None
    refund_desc: Optional[str] = None
    refund_dispute_id: Optional[str] = None
    refund_fee: Optional[str] = None
    refund_status: Optional[str] = None
    refund_type: Optional[str] = None
    seller_id: Optional[str] = None
    start_time: Optional[str] = None
