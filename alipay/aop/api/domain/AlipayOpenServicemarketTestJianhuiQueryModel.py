#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.JhUserPageDetailTest import JhUserPageDetailTest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenServicemarketTestJianhuiQueryModel(AlipayModel):
    jianhui_test: Optional[JhUserPageDetailTest] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    total: Optional[str] = None
