#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinanceTruspleAuthloginSubmitModel(AlipayModel):
    cert_no: Optional[str] = None
    company_cert_no: Optional[str] = None
    company_name: Optional[str] = None
    inst_code: Optional[str] = None
    login_id: Optional[str] = None
    phone_no: Optional[str] = None
    state: Optional[str] = None
    user_name: Optional[str] = None
