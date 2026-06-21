#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.IssueTargetInfoContent import IssueTargetInfoContent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceExpensecontrolQuotaCreateModel(AlipayModel):
    account_id: Optional[str] = None
    agreement_no: Optional[str] = None
    effective_end_date: Optional[str] = None
    effective_start_date: Optional[str] = None
    enterprise_id: Optional[str] = None
    issue_desc: Optional[str] = None
    issue_name: Optional[str] = None
    issue_quota_target_list: Optional[List[IssueTargetInfoContent]] = None
    outer_source_id: Optional[str] = None
    owner_id: Optional[str] = None
    owner_open_id: Optional[str] = None
    owner_type: Optional[str] = None
    platform: Optional[str] = None
    quota_type: Optional[str] = None
    quota_value: Optional[str] = None
    share_mode: Optional[str] = None
    target_id: Optional[str] = None
    target_type: Optional[str] = None
