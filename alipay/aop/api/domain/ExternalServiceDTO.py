#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExternalServiceDTO(AlipayModel):
    service_introduce: Optional[str] = None
    service_key_words: Optional[str] = None
    service_name: Optional[str] = None
