#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Member import Member
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditCreditriskGuarschemeQueryModel(AlipayModel):
    bsn_type: Optional[str] = None
    sale_pd_code: Optional[str] = None
    user: Optional[Member] = None
