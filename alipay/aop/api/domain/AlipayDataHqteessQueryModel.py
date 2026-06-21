#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TestHq import TestHq
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataHqteessQueryModel(AlipayModel):
    test: Optional[TestHq] = None
