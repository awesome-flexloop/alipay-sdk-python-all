#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Marketingtest import Marketingtest
from alipay.aop.api.domain.Marketingtestt import Marketingtestt
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingXuanyitestTransferModel(AlipayModel):
    test: Optional[str] = None
    test_21: Optional[List[Marketingtest]] = None
    test_22: Optional[Marketingtestt] = None
