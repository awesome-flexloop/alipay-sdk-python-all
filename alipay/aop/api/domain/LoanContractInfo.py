#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LoanContractInfo(AlipayModel):
    contract_code: Optional[str] = None
    contract_end_date: Optional[str] = None
    contract_name: Optional[str] = None
    contract_no: Optional[str] = None
    contract_oss_url: Optional[str] = None
    contract_sign_date: Optional[str] = None
    contract_version: Optional[str] = None
