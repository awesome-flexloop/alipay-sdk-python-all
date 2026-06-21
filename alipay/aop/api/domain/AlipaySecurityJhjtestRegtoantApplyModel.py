#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PubNestPub import PubNestPub
from alipay.aop.api.domain.RegressionInDomian import RegressionInDomian
from alipay.aop.api.domain.RegressionPublic import RegressionPublic
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityJhjtestRegtoantApplyModel(AlipayModel):
    a_open_id: Optional[str] = None
    a_test_a: Optional[str] = None
    boolean_a: Optional[str] = None
    comp_a: Optional[RegressionInDomian] = None
    comp_nest: Optional[PubNestPub] = None
    comp_pub: Optional[RegressionPublic] = None
    date_a: Optional[str] = None
    number_a: Optional[str] = None
    string_a: Optional[str] = None
