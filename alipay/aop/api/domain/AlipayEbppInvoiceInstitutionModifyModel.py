#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ModifyIssueRuleDetailInfo import ModifyIssueRuleDetailInfo
from alipay.aop.api.domain.ModifyScopeInfo import ModifyScopeInfo
from alipay.aop.api.domain.ModifyStandardDetailInfo import ModifyStandardDetailInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceInstitutionModifyModel(AlipayModel):
    account_id: Optional[str] = None
    agreement_no: Optional[str] = None
    consult_mode: Optional[str] = None
    effective: Optional[str] = None
    effective_end_date: Optional[str] = None
    effective_start_date: Optional[str] = None
    enterprise_id: Optional[str] = None
    institution_desc: Optional[str] = None
    institution_id: Optional[str] = None
    institution_name: Optional[str] = None
    modify_issue_rule_detail_info: Optional[ModifyIssueRuleDetailInfo] = None
    modify_scope_info: Optional[ModifyScopeInfo] = None
    modify_standard_detail_info: Optional[ModifyStandardDetailInfo] = None
