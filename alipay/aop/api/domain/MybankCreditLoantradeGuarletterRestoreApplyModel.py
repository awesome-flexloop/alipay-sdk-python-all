#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BidDetailVO import BidDetailVO
from alipay.aop.api.domain.EnterpriseCustomerInfoVO import EnterpriseCustomerInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditLoantradeGuarletterRestoreApplyModel(AlipayModel):
    beneficiary_user_info: Optional[EnterpriseCustomerInfoVO] = None
    bid_detail: Optional[BidDetailVO] = None
    decrypt_key: Optional[str] = None
    guar_letter_order_no: Optional[str] = None
    request_id: Optional[str] = None
    scheme_ar_no: Optional[str] = None
