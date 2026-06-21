#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PubNestPub import PubNestPub
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDdtJhjtestCreateModel(AlipayModel):
    com_a: Optional[PubNestPub] = None
    id: Optional[str] = None
    id_openid: Optional[str] = None
    input_a: Optional[str] = None
    input_b: Optional[str] = None
    input_c: Optional[str] = None
    input_d: Optional[str] = None
    input_ee: Optional[str] = None
    map_a_openid: Optional[str] = None
