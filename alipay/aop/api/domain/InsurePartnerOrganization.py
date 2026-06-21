#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsurePartnerOrganization(AlipayModel):
    alipay_account_type: Optional[str] = None
    alipay_id: Optional[str] = None
    alipay_open_id: Optional[str] = None
    cert_name: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    partner_org_id: Optional[str] = None
