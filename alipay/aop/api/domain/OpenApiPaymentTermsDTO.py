#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenApiPaymentTermsItemDTO import OpenApiPaymentTermsItemDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiPaymentTermsDTO(AlipayModel):
    contract_id: Optional[str] = None
    id: Optional[str] = None
    is_default: Optional[str] = None
    other_terms: Optional[str] = None
    pay_on_percent: Optional[str] = None
    payment_name: Optional[str] = None
    payment_terms_item_list: Optional[List[OpenApiPaymentTermsItemDTO]] = None
    payment_type: Optional[str] = None
    sort: Optional[str] = None
    term_source: Optional[str] = None
