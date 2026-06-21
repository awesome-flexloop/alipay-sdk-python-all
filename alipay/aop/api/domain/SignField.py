#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Signer import Signer
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SignField(AlipayModel):
    auto_execute: Optional[str] = None
    signer: Optional[Signer] = None
    struct_key: Optional[str] = None
