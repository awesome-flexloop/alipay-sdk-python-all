#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AccountQuotaDetail import AccountQuotaDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class QuotaQueryResponse(AlipayModel):
    agreement_no: Optional[str] = None
    error_code: Optional[str] = None
    fail_reason: Optional[str] = None
    quota_details: Optional[AccountQuotaDetail] = None
    success: Optional[str] = None
