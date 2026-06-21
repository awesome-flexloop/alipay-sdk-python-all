#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ObjKLineDTO import ObjKLineDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ObjKLineDTOWrapper(AlipayModel):
    data: Optional[ObjKLineDTO] = None
