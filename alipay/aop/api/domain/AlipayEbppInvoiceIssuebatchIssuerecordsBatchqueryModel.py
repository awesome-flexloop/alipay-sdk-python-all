#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceIssuebatchIssuerecordsBatchqueryModel(AlipayModel):
    account_id: Optional[str] = None
    agreement_no: Optional[str] = None
    enterprise_id: Optional[str] = None
    institution_id: Optional[str] = None
    issue_batch_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
