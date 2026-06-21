#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenGoodsCheckDetail import OpenGoodsCheckDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenContentGoodsCheckResult(AlipayModel):
    sub_detail_list: Optional[List[OpenGoodsCheckDetail]] = None
    summary_result: Optional[str] = None
