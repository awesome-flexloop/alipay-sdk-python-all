#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreditLinkAgreementInfo(AlipayModel):
    agreement_path: Optional[str] = None
    agreement_type: Optional[str] = None
    seal_flag: Optional[str] = None
