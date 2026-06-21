#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TestDemo(AlipayModel):
    a_open_id: Optional[str] = None
    a_uid: Optional[str] = None
    date_a: Optional[str] = None
    open_id: Optional[str] = None
    price_a: Optional[str] = None
    string_a: Optional[str] = None
    string_yingshe: Optional[str] = None
    string_yingshe_1_open_id: Optional[str] = None
    string_yingshe_2_openid: Optional[str] = None
    uid: Optional[str] = None
