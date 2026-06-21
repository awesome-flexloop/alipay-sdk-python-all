#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InstitutionScopeInfo import InstitutionScopeInfo
from alipay.aop.api.domain.IssueRuleInfo import IssueRuleInfo
from alipay.aop.api.domain.StandardInfo import StandardInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceInstitutionCreateModel(AlipayModel):
    account_id: Optional[str] = None
    adapter_type: Optional[str] = None
    agreement_no: Optional[str] = None
    consult_mode: Optional[str] = None
    currency: Optional[str] = None
    effective_end_date: Optional[str] = None
    effective_start_date: Optional[str] = None
    enterprise_id: Optional[str] = None
    expense_type: Optional[str] = None
    institution_desc: Optional[str] = None
    institution_name: Optional[str] = None
    institution_scope_info: Optional[InstitutionScopeInfo] = None
    issue_rule_info_list: Optional[List[IssueRuleInfo]] = None
    multi_employee_share_mode: Optional[str] = None
    outer_source_id: Optional[str] = None
    owner_id_list: Optional[str] = None
    owner_open_id_list: Optional[str] = None
    owner_type: Optional[str] = None
    scene_type: Optional[str] = None
    standard_info_list: Optional[List[StandardInfo]] = None
