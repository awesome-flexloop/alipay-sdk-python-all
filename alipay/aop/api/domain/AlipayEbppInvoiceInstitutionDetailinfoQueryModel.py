#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceInstitutionDetailinfoQueryModel(AlipayModel):
    account_id: Optional[str] = None
    agreement_no: Optional[str] = None
    enterprise_id: Optional[str] = None
    institution_id: Optional[str] = None
    outer_source_id: Optional[str] = None
    owner_type: Optional[str] = None
