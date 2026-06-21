#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DatadigitalFincloudFinsaasInsuranceAccidentriskQueryModel(AlipayModel):
    applicant_cert_no: Optional[str] = None
    assess_priority: Optional[str] = None
    auth_agreement: Optional[str] = None
    biz_id: Optional[str] = None
    insured_amt: Optional[str] = None
    insured_cert_no: Optional[str] = None
    product_code: Optional[str] = None
    profession_level: Optional[str] = None
