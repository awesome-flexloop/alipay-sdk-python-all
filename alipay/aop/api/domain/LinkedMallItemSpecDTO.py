#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LinkedMallItemSpecValueDTO import LinkedMallItemSpecValueDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LinkedMallItemSpecDTO(AlipayModel):
    key: Optional[str] = None
    values: Optional[List[LinkedMallItemSpecValueDTO]] = None
