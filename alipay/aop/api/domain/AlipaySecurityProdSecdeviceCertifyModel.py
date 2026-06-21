#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityProdSecdeviceCertifyModel(AlipayModel):
    ifaa_token: Optional[str] = None
    ifaa_version: Optional[str] = None
    ifaf_message: Optional[str] = None
