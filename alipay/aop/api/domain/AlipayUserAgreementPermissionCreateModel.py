#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BusinessParamsMap import BusinessParamsMap
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserAgreementPermissionCreateModel(AlipayModel):
    agreement_no: Optional[str] = None
    business_params: Optional[BusinessParamsMap] = None
    notice_template: Optional[str] = None
    out_request_no: Optional[str] = None
    total_amount: Optional[str] = None
