#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserAuthAgreement(AlipayModel):
    agreement_name: Optional[str] = None
    download_link: Optional[str] = None
    link: Optional[str] = None
