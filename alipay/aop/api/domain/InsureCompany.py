#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsureCompany(AlipayModel):
    alipay_account_no: Optional[str] = None
    alipay_account_open_id: Optional[str] = None
    alipay_account_type: Optional[str] = None
    cert_name: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    channel_account_id: Optional[str] = None
    channel_account_open_id: Optional[str] = None
    channel_account_type: Optional[str] = None
    company_cert_no: Optional[str] = None
    company_name: Optional[str] = None
    phone: Optional[str] = None
