#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InsCertificate import InsCertificate
from alipay.aop.api.domain.InsPerson import InsPerson
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneCouponReceiveModel(AlipayModel):
    applicant: Optional[InsPerson] = None
    certificate: Optional[InsCertificate] = None
    insured: Optional[InsPerson] = None
    market_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    partner_id: Optional[str] = None
    prod_code: Optional[str] = None
    prod_version: Optional[str] = None
    service_scenario: Optional[str] = None
