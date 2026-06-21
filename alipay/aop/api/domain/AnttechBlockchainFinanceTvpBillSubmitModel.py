#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TrustAccountInfo import TrustAccountInfo
from alipay.aop.api.domain.TrustEntityInfo import TrustEntityInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinanceTvpBillSubmitModel(AlipayModel):
    actual_total_amount: Optional[str] = None
    adjusted_amount: Optional[str] = None
    bill_biz_info: Optional[str] = None
    bill_name: Optional[str] = None
    billing_date: Optional[str] = None
    end_date: Optional[str] = None
    expire_time: Optional[str] = None
    original_total_amount: Optional[str] = None
    out_bill_no: Optional[str] = None
    payee_account: Optional[TrustAccountInfo] = None
    payee_entity: Optional[TrustEntityInfo] = None
    payer_entity: Optional[TrustEntityInfo] = None
    product_code: Optional[str] = None
    remark: Optional[str] = None
    start_date: Optional[str] = None
    type: Optional[str] = None
