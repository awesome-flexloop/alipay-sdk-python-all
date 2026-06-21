#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserAgreementAuthApplyModel(AlipayModel):
    agreement_no: Optional[str] = None
    auth_confirm_type: Optional[str] = None
    auth_scene: Optional[str] = None
