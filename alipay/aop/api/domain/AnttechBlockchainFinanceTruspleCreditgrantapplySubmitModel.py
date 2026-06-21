#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CompanyInformation import CompanyInformation
from alipay.aop.api.domain.CreditQuotaDetail import CreditQuotaDetail
from alipay.aop.api.domain.FinAttachment import FinAttachment
from alipay.aop.api.domain.PersonInfo import PersonInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinanceTruspleCreditgrantapplySubmitModel(AlipayModel):
    attachments: Optional[List[FinAttachment]] = None
    borrower_type: Optional[str] = None
    company_credit_inquiry_request_id: Optional[str] = None
    company_info: Optional[CompanyInformation] = None
    ext_info: Optional[str] = None
    external_credit_grant_id: Optional[str] = None
    external_product_code: Optional[str] = None
    external_user_id: Optional[str] = None
    inst_code: Optional[str] = None
    legal_person_info: Optional[PersonInfo] = None
    personal_credit_inquiry_request_id: Optional[str] = None
    quota_details: Optional[List[CreditQuotaDetail]] = None
    risk_info: Optional[str] = None
