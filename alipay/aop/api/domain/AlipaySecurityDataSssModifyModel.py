#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AgreementParams import AgreementParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityDataSssModifyModel(AlipayModel):
    fff: Optional[AgreementParams] = None
    fr: Optional[str] = None
    license_expiry_date: Optional[str] = None
    xxx: Optional[str] = None
    xxx_amount: Optional[str] = None
