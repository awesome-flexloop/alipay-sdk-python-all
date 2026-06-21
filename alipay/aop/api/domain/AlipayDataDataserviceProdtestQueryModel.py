#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ApiScheameOne import ApiScheameOne
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceProdtestQueryModel(AlipayModel):
    date_test: Optional[str] = None
    name: Optional[str] = None
    price: Optional[str] = None
    test_array: Optional[List[ApiScheameOne]] = None
