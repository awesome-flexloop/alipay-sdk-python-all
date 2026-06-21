#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CreditGoInfo import CreditGoInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreditInfoDTO(AlipayModel):
    acceptance_jump_url: Optional[str] = None
    credit_deposit_period_pay_type: Optional[str] = None
    credit_go_info: Optional[CreditGoInfo] = None
    credit_product_code: Optional[str] = None
    no_need_verify_identity: Optional[str] = None
    out_agreement_no: Optional[str] = None
    zm_service_id: Optional[str] = None
