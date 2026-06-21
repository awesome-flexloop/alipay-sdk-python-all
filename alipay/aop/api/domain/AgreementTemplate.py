#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AgreementTemplate(AlipayModel):
    agreement_name: Optional[str] = None
    agreement_template_id: Optional[str] = None
    agreement_url: Optional[str] = None
