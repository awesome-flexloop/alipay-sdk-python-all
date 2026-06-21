#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZmepAnnualReportBasicInfo(AlipayModel):
    address: Optional[str] = None
    control_composition: Optional[str] = None
    email_address: Optional[str] = None
    employee_account: Optional[str] = None
    ep_cert_no: Optional[str] = None
    ep_name: Optional[str] = None
    ep_status: Optional[str] = None
    has_external_guarantee: Optional[str] = None
    has_external_invest: Optional[str] = None
    has_shareholder_equity_transfer: Optional[str] = None
    has_website: Optional[str] = None
    phone_number: Optional[str] = None
    postcode: Optional[str] = None
