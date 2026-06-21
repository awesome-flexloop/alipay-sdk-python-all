#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.HeXiQueryVo import HeXiQueryVo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppHexidemoModifyModel(AlipayModel):
    model: Optional[HeXiQueryVo] = None
    query: Optional[str] = None
