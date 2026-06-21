#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AuthFieldDTO import AuthFieldDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AuthFieldResponse(AlipayModel):
    records: Optional[List[AuthFieldDTO]] = None
