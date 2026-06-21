#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AgreementTextInfo(AlipayModel):
    agreement_text_title: Optional[str] = None
    agreement_text_url: Optional[str] = None
