#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OpenApiPersonSaDTO import OpenApiPersonSaDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiContractCoordinatorDTO(AlipayModel):
    people: Optional[OpenApiPersonSaDTO] = None
    role: Optional[str] = None
