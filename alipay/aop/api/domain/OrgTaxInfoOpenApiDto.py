#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrgTaxInfoOpenApiDto(AlipayModel):
    account_no: Optional[str] = None
    address: Optional[str] = None
    bank_name: Optional[str] = None
    effect_date: Optional[str] = None
    has_elec_account: Optional[str] = None
    is_online_verify: Optional[str] = None
    is_scan: Optional[str] = None
    org_code: Optional[str] = None
    org_id: Optional[str] = None
    phone_no: Optional[str] = None
    rates: Optional[str] = None
    tax_no: Optional[str] = None
    title: Optional[str] = None
    type: Optional[str] = None
