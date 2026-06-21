#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFincoreComplianceRcassetscenterMerchantbaseinfoQueryModel(AlipayModel):
    corp_name: Optional[str] = None
    org_id: Optional[str] = None
    page: Optional[str] = None
    page_size: Optional[str] = None
    source: Optional[str] = None
    unified_social_credit_code: Optional[str] = None
