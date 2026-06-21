#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserAgreementExecutetimeModifyModel(AlipayModel):
    agreement_no: Optional[str] = None
    deduct_permission: Optional[str] = None
    execute_time: Optional[str] = None
    modify_type: Optional[str] = None
