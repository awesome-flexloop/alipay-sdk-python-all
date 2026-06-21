#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainTwcUserinfoMatchModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    call_no_hash: Optional[str] = None
    unify_no: Optional[str] = None
    unify_no_hash: Optional[str] = None
