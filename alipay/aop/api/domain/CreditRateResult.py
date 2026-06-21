#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreditRateResult(AlipayModel):
    cr_rank: Optional[str] = None
    cr_rank_title: Optional[str] = None
    ep_cert_no: Optional[str] = None
    ep_name: Optional[str] = None
    ep_status: Optional[str] = None
    pass_status: Optional[str] = None
