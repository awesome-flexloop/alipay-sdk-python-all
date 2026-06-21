#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalInsuranceUserskipQueryModel(AlipayModel):
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    company_type: Optional[str] = None
    enterprise_id: Optional[str] = None
    name: Optional[str] = None
    open_id: Optional[str] = None
    out_user_id: Optional[str] = None
    product_id: Optional[str] = None
    tpa_id: Optional[str] = None
    user_id: Optional[str] = None
