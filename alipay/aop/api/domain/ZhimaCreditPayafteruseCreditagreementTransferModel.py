#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditPayafteruseCreditagreementTransferModel(AlipayModel):
    category_id: Optional[str] = None
    credit_agreement_id: Optional[str] = None
    deduct_agreement_no: Optional[str] = None
    extend_params: Optional[str] = None
    operation_type: Optional[str] = None
    out_agreement_no: Optional[str] = None
    product_code: Optional[str] = None
    zm_service_id: Optional[str] = None
