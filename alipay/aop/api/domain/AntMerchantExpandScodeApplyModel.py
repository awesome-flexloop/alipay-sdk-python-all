#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ApplyCodeRequest import ApplyCodeRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandScodeApplyModel(AlipayModel):
    apply_code_request: Optional[List[ApplyCodeRequest]] = None
