#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CommerceMedicalBankcardCertificationQueryData(AlipayModel):
    gmt_response: Optional[str] = None
    is_bankcard_certified: Optional[str] = None
