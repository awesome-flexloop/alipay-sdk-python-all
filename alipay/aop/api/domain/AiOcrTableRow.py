#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AiOcrTableContext import AiOcrTableContext
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AiOcrTableRow(AlipayModel):
    row: Optional[List[AiOcrTableContext]] = None
