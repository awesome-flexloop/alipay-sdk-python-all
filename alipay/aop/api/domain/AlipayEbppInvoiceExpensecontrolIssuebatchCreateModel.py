#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.IssueTargetInfoContent import IssueTargetInfoContent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceExpensecontrolIssuebatchCreateModel(AlipayModel):
    account_id: Optional[str] = None
    agreement_no: Optional[str] = None
    batch_no: Optional[str] = None
    effective_end_date: Optional[str] = None
    effective_start_date: Optional[str] = None
    enterprise_id: Optional[str] = None
    institution_id: Optional[str] = None
    issue_desc: Optional[str] = None
    issue_name: Optional[str] = None
    issue_target_info_list: Optional[List[IssueTargetInfoContent]] = None
    quota_type: Optional[str] = None
    share_mode: Optional[str] = None
