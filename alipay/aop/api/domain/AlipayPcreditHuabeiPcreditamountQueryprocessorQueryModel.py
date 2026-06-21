#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TbapiQueryAmountBizContent import TbapiQueryAmountBizContent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiPcreditamountQueryprocessorQueryModel(AlipayModel):
    params: Optional[TbapiQueryAmountBizContent] = None
    user_id: Optional[str] = None
