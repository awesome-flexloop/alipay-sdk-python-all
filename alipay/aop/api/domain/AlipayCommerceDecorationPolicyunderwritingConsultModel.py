#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InsuredVO import InsuredVO
from alipay.aop.api.domain.PolicyOrgHolderVO import PolicyOrgHolderVO
from alipay.aop.api.domain.SubjectMatterVO import SubjectMatterVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceDecorationPolicyunderwritingConsultModel(AlipayModel):
    apply_time: Optional[str] = None
    insurance_company_code: Optional[str] = None
    insured_list: Optional[List[InsuredVO]] = None
    open_jzb_pid: Optional[str] = None
    order_amount: Optional[str] = None
    out_order_no: Optional[str] = None
    policy_end_date: Optional[str] = None
    policy_org_holder: Optional[PolicyOrgHolderVO] = None
    policy_start_date: Optional[str] = None
    product_code: Optional[str] = None
    project_file_id: Optional[str] = None
    project_id: Optional[str] = None
    subject_matter: Optional[List[SubjectMatterVO]] = None
