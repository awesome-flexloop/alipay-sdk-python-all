#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OpenApiPersonSaDTO import OpenApiPersonSaDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiCommentDTO(AlipayModel):
    comment: Optional[str] = None
    confirm_date: Optional[str] = None
    confirm_type: Optional[str] = None
    people: Optional[OpenApiPersonSaDTO] = None
