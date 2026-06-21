#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InstallmentDetail import InstallmentDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinanceTruspleLoanrepaySubmitModel(AlipayModel):
    actual_repaid_amount: Optional[str] = None
    external_loan_id: Optional[str] = None
    external_repay_request_id: Optional[str] = None
    external_user_id: Optional[str] = None
    fund_channel: Optional[str] = None
    fund_message: Optional[str] = None
    inst_code: Optional[str] = None
    installment_details: Optional[List[InstallmentDetail]] = None
    repay_amount_currency: Optional[str] = None
    repay_time: Optional[str] = None
    repay_type: Optional[str] = None
