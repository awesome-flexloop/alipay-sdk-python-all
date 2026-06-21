#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ContractInformation(AlipayModel):
    contract_id: Optional[str] = None
    contract_period: Optional[str] = None
    contract_status: Optional[str] = None
    contract_title: Optional[str] = None
    other_company: Optional[str] = None
    other_company_location: Optional[str] = None
    our_company: Optional[str] = None
    our_company_name: Optional[str] = None
    region: Optional[str] = None
    sign_order: Optional[str] = None
    sign_remark: Optional[str] = None
    tenant: Optional[str] = None
