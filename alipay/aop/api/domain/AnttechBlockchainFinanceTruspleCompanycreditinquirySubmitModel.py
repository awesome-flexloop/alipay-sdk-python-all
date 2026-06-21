#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FinAttachment import FinAttachment
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinanceTruspleCompanycreditinquirySubmitModel(AlipayModel):
    attachments: Optional[List[FinAttachment]] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    company_english_name: Optional[str] = None
    company_name: Optional[str] = None
    external_product_code: Optional[str] = None
    external_user_id: Optional[str] = None
    inquiry_reason: Optional[str] = None
    inquiry_template: Optional[str] = None
    inst_code: Optional[str] = None
    request_id: Optional[str] = None
