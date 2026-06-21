#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenApiAuthAmountDTO import OpenApiAuthAmountDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiAuthAmountInfoDTO(AlipayModel):
    amounts: Optional[List[OpenApiAuthAmountDTO]] = None
    rule_code: Optional[str] = None
    rule_name: Optional[str] = None
