#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryCareertrainingUsercertificateModifyModel(AlipayModel):
    biz_code: Optional[str] = None
    certificate_code: Optional[str] = None
    certificate_name: Optional[str] = None
    certification_time: Optional[str] = None
    open_id: Optional[str] = None
    rating_org: Optional[str] = None
    user_certificate_code: Optional[str] = None
    user_certificate_level: Optional[str] = None
    user_id: Optional[str] = None
