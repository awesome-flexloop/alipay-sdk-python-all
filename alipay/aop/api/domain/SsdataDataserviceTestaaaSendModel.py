#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DumTestFFAA import DumTestFFAA
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SsdataDataserviceTestaaaSendModel(AlipayModel):
    body_a: Optional[DumTestFFAA] = None
    tes_1: Optional[str] = None
    test_2: Optional[str] = None
