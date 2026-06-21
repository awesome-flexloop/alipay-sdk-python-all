#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RubbishDTO import RubbishDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCognitiveClassificationCategorySyncModel(AlipayModel):
    biz_code: Optional[str] = None
    city_code: Optional[str] = None
    rubbish_list: Optional[List[RubbishDTO]] = None
