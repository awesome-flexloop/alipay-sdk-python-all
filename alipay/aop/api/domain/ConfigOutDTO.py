#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FieldOutDTO import FieldOutDTO
from alipay.aop.api.domain.PropertyOutDTO import PropertyOutDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ConfigOutDTO(AlipayModel):
    fields: Optional[List[FieldOutDTO]] = None
    model_code: Optional[str] = None
    props: Optional[PropertyOutDTO] = None
