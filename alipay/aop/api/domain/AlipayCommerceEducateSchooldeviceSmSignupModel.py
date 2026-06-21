#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateSchooldeviceSmSignupModel(AlipayModel):
    activity_code: Optional[str] = None
    biz_code: Optional[str] = None
    business_inner_image: Optional[str] = None
    business_license_image: Optional[str] = None
    business_outer_image: Optional[str] = None
    cooperation_agreement_image: Optional[str] = None
    legal_person_certification_image: Optional[str] = None
    sm_id: Optional[str] = None
