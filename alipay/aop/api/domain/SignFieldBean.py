#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SignerBean import SignerBean
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SignFieldBean(AlipayModel):
    sign_field_type: Optional[str] = None
    signer: Optional[SignerBean] = None
    struct_key: Optional[str] = None
