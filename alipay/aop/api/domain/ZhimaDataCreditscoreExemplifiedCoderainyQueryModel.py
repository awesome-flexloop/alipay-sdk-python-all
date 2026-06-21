#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaDataCreditscoreExemplifiedCoderainyQueryModel(AlipayModel):
    boolean_a: Optional[str] = None
    openid: Optional[str] = None
    string_a: Optional[str] = None
    testcase_openid: Optional[str] = None
    uid: Optional[str] = None
