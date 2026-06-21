#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AgreementSignInfoDTO(AlipayModel):
    sign_notify_url: Optional[str] = None
    sign_return_url: Optional[str] = None
