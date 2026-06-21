#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ApplyCodeResult import ApplyCodeResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApplyCodeResponse(AlipayModel):
    apply_code_result: Optional[List[ApplyCodeResult]] = None
