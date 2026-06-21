#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EnterpriceSubsidyMsData(AlipayModel):
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    claim_no: Optional[str] = None
    claim_time: Optional[str] = None
    company_name: Optional[str] = None
    cur_company_id: Optional[str] = None
    father_company_id: Optional[str] = None
    father_company_name: Optional[str] = None
    mdtrt_id: Optional[str] = None
    medical_org_id: Optional[str] = None
    medical_org_name: Optional[str] = None
    name: Optional[str] = None
    pay_fund_order_id: Optional[str] = None
    pay_time: Optional[str] = None
    residue_amount: Optional[str] = None
    setl_id: Optional[str] = None
    total_claim_amount: Optional[str] = None
