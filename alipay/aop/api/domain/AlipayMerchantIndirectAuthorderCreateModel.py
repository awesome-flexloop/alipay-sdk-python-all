#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AuthIdentityInfo import AuthIdentityInfo
from alipay.aop.api.domain.IndirectBenefitPersonInfo import IndirectBenefitPersonInfo
from alipay.aop.api.domain.IndirectContactPersonInfo import IndirectContactPersonInfo
from alipay.aop.api.domain.IndirectExtraCredentials import IndirectExtraCredentials
from alipay.aop.api.domain.IndirectLegalPersonInfo import IndirectLegalPersonInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantIndirectAuthorderCreateModel(AlipayModel):
    auth_identity_info: Optional[AuthIdentityInfo] = None
    benefit_person_info: Optional[IndirectBenefitPersonInfo] = None
    contact_person_info: Optional[IndirectContactPersonInfo] = None
    extra_credentials: Optional[IndirectExtraCredentials] = None
    legal_person_info: Optional[IndirectLegalPersonInfo] = None
    out_biz_no: Optional[str] = None
    source: Optional[str] = None
