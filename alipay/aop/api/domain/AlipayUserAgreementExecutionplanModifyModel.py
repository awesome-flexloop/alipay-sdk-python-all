#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserAgreementExecutionplanModifyModel(AlipayModel):
    agreement_no: Optional[str] = None
    deduct_time: Optional[str] = None
    memo: Optional[str] = None
