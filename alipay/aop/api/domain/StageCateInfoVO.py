#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CateInfoVO import CateInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StageCateInfoVO(AlipayModel):
    cate_infos: Optional[List[CateInfoVO]] = None
    code: Optional[str] = None
    name: Optional[str] = None
