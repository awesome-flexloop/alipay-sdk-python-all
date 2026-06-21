#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.QuoteTagDTO import QuoteTagDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ObjQuoteTagDTO(AlipayModel):
    obj_id: Optional[str] = None
    tags: Optional[List[QuoteTagDTO]] = None
