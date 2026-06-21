#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InstitutionVO import InstitutionVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AgreementView(AlipayModel):
    agreement_status: Optional[str] = None
    agreement_version: Optional[str] = None
    code: Optional[str] = None
    content: Optional[str] = None
    content_type: Optional[str] = None
    contract_no: Optional[str] = None
    force_read: Optional[str] = None
    fund_supplier: Optional[InstitutionVO] = None
    mandatory_reading_time: Optional[str] = None
    name: Optional[str] = None
