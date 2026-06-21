#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PropertyOutDTO import PropertyOutDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FieldOutDTO(AlipayModel):
    code: Optional[str] = None
    props: Optional[PropertyOutDTO] = None
