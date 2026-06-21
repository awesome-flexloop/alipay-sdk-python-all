#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditLoantradeGuarletterCompensateApplyModel(AlipayModel):
    apply_user_cert_no: Optional[str] = None
    apply_user_name: Optional[str] = None
    apply_user_phone: Optional[str] = None
    beneficiary_bank_card_no: Optional[str] = None
    beneficiary_bank_name: Optional[str] = None
    file_list: Optional[str] = None
    guar_letter_order_no: Optional[str] = None
    reason: Optional[str] = None
    request_id: Optional[str] = None
    scheme_ar_no: Optional[str] = None
