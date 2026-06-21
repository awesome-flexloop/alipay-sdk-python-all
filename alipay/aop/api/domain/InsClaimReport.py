#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InsClaim import InsClaim
from alipay.aop.api.domain.InsClaimAttachment import InsClaimAttachment
from alipay.aop.api.domain.InsClaimReportProgress import InsClaimReportProgress
from alipay.aop.api.domain.InsPerson import InsPerson
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsClaimReport(AlipayModel):
    accident_address: Optional[str] = None
    accident_desc: Optional[str] = None
    accident_time: Optional[str] = None
    attachments: Optional[List[InsClaimAttachment]] = None
    biz_data: Optional[str] = None
    claim_report_no: Optional[str] = None
    claim_report_type: Optional[str] = None
    claims: Optional[List[InsClaim]] = None
    progress: Optional[List[InsClaimReportProgress]] = None
    report_reject_reason: Optional[str] = None
    reporter: Optional[InsPerson] = None
    source: Optional[str] = None
    status: Optional[str] = None
