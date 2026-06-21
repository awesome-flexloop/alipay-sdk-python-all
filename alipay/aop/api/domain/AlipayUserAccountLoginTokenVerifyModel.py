#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.VerifyExtraParams import VerifyExtraParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserAccountLoginTokenVerifyModel(AlipayModel):
    extra_params: Optional[VerifyExtraParams] = None
    login_token: Optional[str] = None
    source: Optional[str] = None
