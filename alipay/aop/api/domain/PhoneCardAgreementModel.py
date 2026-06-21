#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PhoneCardAgreementModel(AlipayModel):
    agreement_content: Optional[str] = None
    agreement_id: Optional[str] = None
    agreement_title: Optional[str] = None
    agreement_type: Optional[str] = None
