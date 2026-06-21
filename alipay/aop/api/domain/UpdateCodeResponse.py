#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.UpdateCodeResult import UpdateCodeResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UpdateCodeResponse(AlipayModel):
    update_code_result: Optional[List[UpdateCodeResult]] = None
