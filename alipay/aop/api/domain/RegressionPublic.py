#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.JhjTestNew import JhjTestNew
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RegressionPublic(AlipayModel):
    a_open_id: Optional[str] = None
    a_test_a: Optional[str] = None
    b: Optional[str] = None
    com_a: Optional[JhjTestNew] = None
    date: Optional[str] = None
    input_a: Optional[str] = None
    new_a: Optional[str] = None
