#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalEnterprisesubsidyFailureTransferModel(AlipayModel):
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    cur_company_id: Optional[str] = None
    father_company_id: Optional[str] = None
    mdtrt_id: Optional[str] = None
    name: Optional[str] = None
    setl_id: Optional[str] = None
