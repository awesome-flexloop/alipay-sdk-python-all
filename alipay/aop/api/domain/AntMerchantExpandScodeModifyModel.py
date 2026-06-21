#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.UpdateCodeRequest import UpdateCodeRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandScodeModifyModel(AlipayModel):
    update_code_request: Optional[List[UpdateCodeRequest]] = None
