#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreditBankCertificateExperience(AlipayModel):
    cert_exp_outer_id: Optional[str] = None
    certificate_level: Optional[str] = None
    certificate_name: Optional[str] = None
    experience_time: Optional[str] = None
    inst_name: Optional[str] = None
