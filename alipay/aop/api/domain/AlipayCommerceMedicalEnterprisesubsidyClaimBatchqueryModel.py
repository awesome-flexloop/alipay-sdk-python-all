#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalEnterprisesubsidyClaimBatchqueryModel(AlipayModel):
    cur_company_id: Optional[str] = None
    end_datetime: Optional[str] = None
    father_company_id: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    start_datetime: Optional[str] = None
