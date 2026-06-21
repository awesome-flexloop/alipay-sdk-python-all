#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaymentPlanItemDTO(AlipayModel):
    ext: Optional[str] = None
    item_digest_cn: Optional[str] = None
    item_digest_en: Optional[str] = None
    item_type: Optional[str] = None
    need_invoice: Optional[str] = None
    pay_apply_date: Optional[str] = None
    pay_ref_type: Optional[str] = None
    pay_term: Optional[str] = None
    pay_term_type: Optional[str] = None
    payment_amount: Optional[str] = None
    payment_percent: Optional[str] = None
    payment_plan_item_id: Optional[str] = None
    phase: Optional[str] = None
    terms: Optional[str] = None
