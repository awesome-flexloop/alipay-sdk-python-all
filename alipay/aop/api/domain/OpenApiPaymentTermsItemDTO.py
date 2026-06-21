#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiPaymentTermsItemDTO(AlipayModel):
    id: Optional[str] = None
    need_invoice: Optional[str] = None
    pay_base: Optional[str] = None
    pay_pre_type: Optional[str] = None
    pay_ref_type: Optional[str] = None
    pay_term: Optional[str] = None
    pay_term_type: Optional[str] = None
    payment_amount: Optional[str] = None
    payment_item_type: Optional[str] = None
    payment_percent: Optional[str] = None
    payment_terms_id: Optional[str] = None
    phase: Optional[str] = None
    terms: Optional[str] = None
    terms_cn: Optional[str] = None
    terms_en: Optional[str] = None
